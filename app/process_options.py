"""Keep captured Windows helper commands out of the user's desktop."""

import os
import subprocess


def quiet_process_options():
    return {"creationflags": subprocess.CREATE_NO_WINDOW} if os.name == "nt" else {}
