"""Small desktop entry point; session URLs remain in memory and the user's browser."""

import argparse
import sys
import webbrowser
from pathlib import Path

HELP_URL = "https://github.com/YoanKirilov/MSc-Major-Project#readme"


def setup_help():
    local = Path(__file__).resolve().parents[1] / "docs" / "launcher-help.html"
    return local.as_uri() if local.is_file() else HELP_URL


def critical(message):
    if sys.platform == "win32":
        import ctypes

        ctypes.windll.user32.MessageBoxW(None, message, "NetGuard AI", 0x10)
    elif sys.stderr is not None:
        print(message, file=sys.stderr)


class LauncherWindow:
    def __init__(
        self,
        root,
        backend,
        control,
        *,
        opener=webbrowser.open,
        auto_open=True,
        background=False,
        tray=None,
    ):
        import tkinter as tk
        from tkinter import ttk

        self.root, self.backend, self.control = root, backend, control
        self.opener, self.auto_open = opener, auto_open
        self.background, self.tray = background, tray
        self.opened = False
        self.closing = False
        self.last_phase = None
        root.title("NetGuard AI")
        root.geometry("520x300")
        root.minsize(440, 280)
        icon = Path(__file__).resolve().parent / "static" / "favicon.ico"
        if sys.platform == "win32" and icon.is_file():
            root.iconbitmap(default=str(icon))
        frame = ttk.Frame(root, padding=22)
        frame.grid(sticky="nsew")
        root.columnconfigure(0, weight=1)
        root.rowconfigure(0, weight=1)
        frame.columnconfigure(0, weight=1)
        ttk.Label(frame, text="NetGuard AI", font=("Segoe UI", 20, "bold")).grid(
            row=0, column=0, sticky="w", pady=(0, 8)
        )
        ttk.Label(frame, text="Your local network checks and saved reports").grid(
            row=1, column=0, sticky="w", pady=(0, 18)
        )
        self.status = tk.StringVar(value="Starting NetGuard...")
        self.status_label = ttk.Label(frame, textvariable=self.status, wraplength=470)
        self.status_label.grid(row=2, column=0, sticky="nw", pady=(0, 10))
        frame.rowconfigure(2, weight=1)
        self.progress = ttk.Progressbar(frame, mode="indeterminate")
        self.progress.grid(row=3, column=0, sticky="ew", pady=(0, 15))
        actions = ttk.Frame(frame)
        actions.grid(row=4, column=0, sticky="w")
        self.open_button = ttk.Button(actions, text="Open NetGuard", command=self.open)
        self.open_button.grid(row=0, column=0, padx=(0, 8))
        self.open_button.state(["disabled"])
        self.retry_button = ttk.Button(actions, text="Try again", command=self.retry)
        self.retry_button.grid(row=0, column=1, padx=(0, 8))
        self.retry_button.grid_remove()
        ttk.Button(actions, text="Setup help", command=self.help).grid(row=0, column=2)
        self.close_button = ttk.Button(frame, text="Close NetGuard", command=self.close)
        self.close_button.grid(row=5, column=0, sticky="w", pady=(14, 0))
        frame.bind(
            "<Configure>",
            lambda event: self.status_label.configure(wraplength=max(250, event.width - 44)),
        )
        root.protocol("WM_DELETE_WINDOW", self.close)
        root.bind("<Escape>", lambda _event: self.close())
        self.progress.start(12)
        self.backend.start()
        root.after(100, self.poll)

    def show_window(self):
        self.root.deiconify()
        self.root.lift()

    def open(self):
        if self.closing:
            return
        if not self.backend.url:
            self.auto_open, self.opened = True, False
            return
        try:
            opened = self.opener(self.backend.url)
        except OSError:
            opened = False
        if opened is False:
            self.show_window()
            self.status.set(
                "Your browser could not open. Check the default browser "
                "and try Open NetGuard again."
            )

    def help(self):
        self.opener(setup_help())

    def retry(self):
        self.opened = False
        self.backend.start()

    def poll(self):
        phase = self.backend.phase
        if phase != self.last_phase:
            self.last_phase = phase
            self.status.set(self.backend.message)
            busy = phase in {"starting", "stopping"}
            if busy:
                self.progress.grid()
                self.progress.start(12)
            else:
                self.progress.stop()
                self.progress.grid_remove()
            self.open_button.state(
                ["!disabled"] if phase in {"ready", "external"} else ["disabled"]
            )
            if phase == "error":
                self.show_window()
                self.retry_button.grid()
            else:
                self.retry_button.grid_remove()
            self.close_button.configure(
                text="Close launcher" if phase == "external" else "Close NetGuard"
            )
            if self.tray is not None:
                self.tray.close_label = (
                    "Close launcher" if phase == "external" else "Close NetGuard"
                )
            if phase == "stopped" and not self.closing:
                self.show_window()
        if phase in {"ready", "external"} and not self.opened:
            self.opened = True
            if self.auto_open:
                self.open()
        try:
            requested = self.control.poll()
        except (OSError, ValueError):
            requested = False
        if requested and not self.closing:
            if not self.background:
                self.show_window()
            self.open()
        if self.tray is not None and not self.closing:
            for action in self.tray.poll():
                handlers = {
                    "open": self.open,
                    "help": self.help,
                    "close": self.close,
                    "show": self.show_window,
                }
                if action in handlers:
                    handlers[action]()
        if self.closing and not self.backend.alive():
            self.root.destroy()
            return
        self.root.after(150, self.poll)

    def close(self):
        from tkinter import messagebox

        if self.closing:
            return
        if (
            self.backend.owned
            and self.backend.alive()
            and not messagebox.askokcancel(
                "Close NetGuard?",
                "Any checks still running will stop. Completed results will remain saved. "
                "Close NetGuard?",
                parent=self.root,
            )
        ):
            return
        self.closing = True
        self.backend.stop()
        self.open_button.state(["disabled"])
        self.close_button.state(["disabled"])


def main(argv=None):
    parser = argparse.ArgumentParser(description="Open NetGuard without a terminal")
    parser.add_argument(
        "--no-browser", action="store_true", help="Keep the browser closed until Open is pressed"
    )
    parser.add_argument(
        "--window", action="store_true", help="Show the startup window for troubleshooting"
    )
    args = parser.parse_args(argv)
    control = None
    backend = None
    tray = None
    try:
        import tkinter as tk

        from app.config import load_config
        from app.launcher_control import LauncherControl
        from app.launcher_runtime import DesktopBackend

        config = load_config()
        control = LauncherControl(config.data_dir)
        if not control.acquire():
            if control.forward():
                return 0
            critical(
                "NetGuard's launcher is still opening or closing. Wait a moment, then try again."
            )
            return 1
        root = tk.Tk()
        background = sys.platform == "win32" and not args.window
        if background:
            root.withdraw()
            try:
                from app.launcher_tray import NativeTray

                tray = NativeTray(Path(__file__).resolve().parent / "static" / "favicon.ico")
            except OSError:
                # Keep visible controls if the Windows notification area is unavailable.
                background = False
                root.deiconify()
        backend = DesktopBackend(config)
        LauncherWindow(
            root,
            backend,
            control,
            auto_open=not args.no_browser,
            background=background,
            tray=tray,
        )
        root.mainloop()
        return 0
    except ImportError:
        critical(
            "NetGuard needs its initial Python setup, including Tcl/Tk and the application "
            "dependencies. Open docs/launcher-help.html in the project folder for instructions."
        )
        return 1
    except (OSError, ValueError, tk.TclError):
        critical(
            "NetGuard could not open its launcher. "
            "Check that the saved data folder is available and writable."
        )
        return 1
    finally:
        if tray is not None:
            tray.close()
        if backend is not None:
            backend.stop()
            if backend.thread is not None:
                backend.thread.join(timeout=30)
        if control is not None:
            control.close()


if __name__ == "__main__":
    raise SystemExit(main())
