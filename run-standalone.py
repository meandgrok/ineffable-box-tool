#!/usr/bin/env python3
"""ineffable-box standalone launcher: start the local server and open it in the browser.

    python run-standalone.py            # http://127.0.0.1:43120/
    python run-standalone.py --no-open  # start the server without opening a browser

Works on Windows, Linux, and macOS. The server listens on 127.0.0.1 only.
Drops are saved as small .ineff.json files in prod/paper/.
"""

from __future__ import annotations

import subprocess
import sys
import threading
import time
import urllib.request
import webbrowser
from pathlib import Path

sys.dont_write_bytecode = True

ROOT = Path(__file__).resolve().parent
SERVER = ROOT / "prod" / "box_sys" / "server.py"
PORT = "43120"
URL = f"http://127.0.0.1:{PORT}/"
HEALTH = f"http://127.0.0.1:{PORT}/api/health"


def healthy() -> bool:
    try:
        with urllib.request.urlopen(HEALTH, timeout=1.0) as resp:
            return resp.status == 200
    except Exception:
        return False


def main() -> int:
    if not SERVER.is_file():
        print(f"server missing: {SERVER}", file=sys.stderr)
        return 1
    open_browser = "--no-open" not in sys.argv[1:]
    if healthy():
        print(f"ineffable-box is already running at {URL}")
        if open_browser:
            webbrowser.open(URL)
        return 0
    import os

    env = dict(os.environ)
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    proc = subprocess.Popen([sys.executable, str(SERVER)], cwd=str(SERVER.parent), env=env)
    print(f"ineffable-box on {URL} (loopback only)")
    print("Press Ctrl+C to stop.")
    if open_browser:
        def opener() -> None:
            for _ in range(100):
                if healthy():
                    webbrowser.open(URL)
                    return
                if proc.poll() is not None:
                    return
                time.sleep(0.2)
        threading.Thread(target=opener, daemon=True).start()
    try:
        return proc.wait()
    except KeyboardInterrupt:
        proc.terminate()
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()
        print("\nbye")
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
