"""Forward repeated desktop opens without saving or returning session credentials."""

import json
import os
import tempfile
import time
from pathlib import Path
from uuid import UUID, uuid4

from filelock import FileLock, Timeout


class LauncherControl:
    def __init__(self, data_dir):
        self.root = Path(data_dir).resolve()
        self.root.mkdir(parents=True, exist_ok=True)
        self.lock = FileLock(str(self.root / "launcher.lock"))
        self.info = self.root / "launcher.json"
        self.request = self.root / "launcher-open.json"
        self.run_id = str(uuid4())
        self.last_request = None
        self.owned = False

    @staticmethod
    def read(path):
        if path.is_symlink() or not path.is_file() or path.stat().st_size > 1024:
            raise ValueError("Invalid launcher message")
        value = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(value, dict) or value.get("version") != 1:
            raise ValueError("Unknown launcher message")
        return value

    def write(self, path, value):
        if path.parent != self.root or path.is_symlink():
            raise ValueError("Invalid launcher message path")
        payload = json.dumps(value)
        if len(payload.encode("utf-8")) > 1024:
            raise ValueError("Launcher message is too large")
        fd, temporary = tempfile.mkstemp(prefix=".launcher-", dir=self.root)
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as handle:
                handle.write(payload)
            os.replace(temporary, path)
        finally:
            Path(temporary).unlink(missing_ok=True)

    def acquire(self):
        try:
            self.lock.acquire(timeout=0)
        except Timeout:
            return False
        self.owned = True
        self.acknowledge()
        return True

    def acknowledge(self):
        self.write(
            self.info,
            {"version": 1, "run_id": self.run_id, "last_request": self.last_request},
        )

    def poll(self):
        if not self.owned:
            return False
        try:
            value = self.read(self.request)
            request_id = str(UUID(value["request_id"]))
            valid = (
                value.get("run_id") == self.run_id
                and value.get("action") == "open"
                and request_id != self.last_request
            )
        except (OSError, ValueError, KeyError, TypeError, AttributeError):
            return False
        if not valid:
            return False
        self.last_request = request_id
        self.acknowledge()
        return True

    def forward(self, timeout=5):
        # Request only a browser open; never put an address or credential in these files.
        request_id = str(uuid4())
        deadline = time.monotonic() + timeout
        sent_to = None
        while time.monotonic() < deadline:
            try:
                info = self.read(self.info)
                run_id = str(UUID(info["run_id"]))
                if info.get("last_request") == request_id:
                    return True
                if sent_to != run_id:
                    self.write(
                        self.request,
                        {
                            "version": 1,
                            "run_id": run_id,
                            "request_id": request_id,
                            "action": "open",
                        },
                    )
                    sent_to = run_id
            except (OSError, ValueError, KeyError, TypeError, AttributeError):
                sent_to = None
            time.sleep(0.1)
        return False

    def close(self):
        if not self.owned:
            return
        try:
            for path in (self.info, self.request):
                try:
                    if self.read(path).get("run_id") == self.run_id:
                        path.unlink()
                except (OSError, ValueError):
                    continue
        finally:
            self.owned = False
            self.lock.release()
