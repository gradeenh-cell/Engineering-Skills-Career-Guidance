import os
import subprocess
import sys
import time
import requests
import webview
from run_streamlit import start_streamlit

URL = "http://127.0.0.1:8501"


def wait_for_server(url: str, timeout: int = 35) -> bool:
    deadline = time.time() + timeout
    while time.time() < deadline:
        try:
            r = requests.get(url, timeout=1.5)
            if r.status_code == 200:
                return True
        except requests.RequestException:
            time.sleep(0.4)
    return False


def launch_server_process():
    if getattr(sys, "frozen", False):
        cmd = [sys.executable, "--streamlit-worker"]
    else:
        cmd = [sys.executable, os.path.abspath(__file__), "--streamlit-worker"]

    creationflags = subprocess.CREATE_NO_WINDOW if sys.platform == "win32" else 0
    return subprocess.Popen(cmd, creationflags=creationflags)


if __name__ == "__main__":
    if "--streamlit-worker" in sys.argv:
        start_streamlit()
        sys.exit(0)

    proc = launch_server_process()
    try:
        if not wait_for_server(URL, timeout=35):
            raise RuntimeError("تعذر تشغيل خادم Streamlit على المنفذ 8501.")

        webview.create_window(
            "Engineering Skills & Career Guidance",
            URL,
            width=1000,
            height=700,
            maximized=True,
            resizable=False,
        )
        webview.start()
    finally:
        if proc.poll() is None:
            proc.terminate()