"""Own a loopback backend for the desktop window, with no terminal dependency."""

import http.client
import socket
import threading
from pathlib import Path

from filelock import FileLock, Timeout


def is_netguard(port):
    connection = http.client.HTTPConnection("127.0.0.1", port, timeout=1)
    try:
        connection.request("GET", "/")
        response = connection.getresponse()
        return response.status == 200 and response.getheader("X-NetGuard-Contract") is not None
    except (OSError, http.client.HTTPException):
        return False
    finally:
        connection.close()


def logging_config(path):
    # Keep bounded local diagnostics without console streams or access URLs.
    return {
        "version": 1,
        "disable_existing_loggers": False,
        "formatters": {"plain": {"format": "%(asctime)s %(levelname)s %(message)s"}},
        "handlers": {
            "local": {
                "class": "logging.handlers.RotatingFileHandler",
                "filename": str(path),
                "maxBytes": 1024 * 1024,
                "backupCount": 1,
                "encoding": "utf-8",
                "formatter": "plain",
            }
        },
        "loggers": {
            "uvicorn": {"handlers": ["local"], "level": "INFO", "propagate": False},
            "uvicorn.error": {"level": "INFO"},
            "uvicorn.access": {"handlers": [], "propagate": False},
        },
    }


class DesktopBackend:
    def __init__(self, config, *, app_factory=None, server_factory=None):
        self.config = config
        self.app_factory = app_factory
        self.server_factory = server_factory
        self.phase = "idle"
        self.message = "Ready to start NetGuard."
        self.url = None
        self.server = None
        self.thread = None
        self.owned = False
        self.stop_requested = threading.Event()
        self.log_path = Path(config.data_dir) / "launcher.log"

    def start(self):
        if self.thread and self.thread.is_alive():
            return
        self.phase = "starting"
        self.message = "Starting NetGuard. Your browser will open when it is ready."
        self.url = None
        self.server = None
        self.owned = False
        self.stop_requested.clear()
        self.thread = threading.Thread(target=self._run, name="netguard-desktop", daemon=True)
        self.thread.start()

    def _run(self):
        listener = None
        try:
            root = Path(self.config.data_dir)
            root.mkdir(parents=True, exist_ok=True)
            try:
                with FileLock(str(root / "app-instance.lock"), timeout=0):
                    pass
            except Timeout:
                if is_netguard(self.config.port):
                    self.url = f"http://127.0.0.1:{self.config.port}/"
                    self.message = (
                        "NetGuard is already running outside this launcher. Open its browser "
                        "window; close that instance first if it asks for a new session."
                    )
                    self.phase = "external"
                    return
                raise RuntimeError("existing_instance") from None
            if self.stop_requested.is_set():
                return
            # Reserve the port before starting services or recovering saved jobs.
            listener = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            try:
                listener.bind(("127.0.0.1", self.config.port))
            except OSError:
                listener.close()
                listener = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                listener.bind(("127.0.0.1", 0))
            listener.listen(128)
            port = listener.getsockname()[1]
            self.config.port = port
            # The request boundary must use the same port as the reserved socket.
            import uvicorn

            from app.main import create_app
            from app.security.session import SessionManager

            manager = SessionManager()
            backend = self

            class ReadyServer(uvicorn.Server):
                async def startup(self, sockets=None):
                    await super().startup(sockets=sockets)
                    if self.started:
                        backend.owned = True
                        backend.url = manager.get_bootstrap_url(port)
                        backend.message = (
                            "NetGuard is running. Keep this launcher open while using the app."
                        )
                        backend.phase = "ready"

            factory = self.app_factory or create_app
            server_factory = self.server_factory or ReadyServer
            self.server = server_factory(
                uvicorn.Config(
                    factory(session_manager=manager, config=self.config),
                    host="127.0.0.1",
                    port=port,
                    log_config=logging_config(self.log_path),
                    access_log=False,
                    timeout_graceful_shutdown=15,
                )
            )
            if self.stop_requested.is_set():
                return
            self.server.run(sockets=[listener])
            if not self.server.started and not self.stop_requested.is_set():
                raise RuntimeError("startup_failed")
        except ImportError:
            self.message = (
                "NetGuard's setup is incomplete. Open Setup help, then install the missing "
                "application components before trying again."
            )
            self.phase = "error"
        except (Exception, SystemExit):
            self.message = (
                "NetGuard could not start. Check that another instance is closed and the saved "
                "data folder is available. Setup help explains the next steps."
            )
            self.phase = "error"
        finally:
            if listener is not None:
                listener.close()
            if self.phase not in {"external", "error"}:
                self.phase = "stopped"
                self.message = "NetGuard has closed. Your saved reports remain available."

    def stop(self):
        self.stop_requested.set()
        if self.server is not None:
            self.server.should_exit = True
        if self.owned:
            self.phase = "stopping"
            self.message = "Closing NetGuard and saving completed work. Please wait."

    def alive(self):
        return bool(self.thread and self.thread.is_alive())
