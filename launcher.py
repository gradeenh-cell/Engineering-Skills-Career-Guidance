import subprocess
import sys
import time
import socket
import webbrowser
import os


def get_free_port():
    s = socket.socket()
    s.bind(("127.0.0.1", 0))
    port = s.getsockname()[1]
    s.close()
    return port


port = get_free_port()

app_path = os.path.join(os.path.dirname(__file__), "app.py")

streamlit = subprocess.Popen(
    [
        sys.executable,
        "-m",
        "streamlit",
        "run",
        app_path,
        "--server.headless=true",
        "--server.port",
        str(port),
        "--browser.gatherUsageStats=false",
    ],
    stdout=subprocess.DEVNULL,
    stderr=subprocess.DEVNULL,
)

url = f"http://127.0.0.1:{port}"

for _ in range(30):
    try:
        import urllib.request
        urllib.request.urlopen(url)
        break
    except:
        time.sleep(1)

edge_paths = [
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
]

opened = False

for edge in edge_paths:
    if os.path.exists(edge):
        subprocess.Popen([edge, "--new-window", url])
        opened = True
        break

if not opened:
    webbrowser.open(url)

streamlit.wait()