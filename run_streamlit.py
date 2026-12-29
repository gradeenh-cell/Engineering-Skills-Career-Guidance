import os
import sys
from streamlit.web import cli as stcli


def start_streamlit():
    if getattr(sys, "frozen", False):
        base_path = sys._MEIPASS
    else:
        base_path = os.path.dirname(os.path.abspath(__file__))

    os.chdir(base_path)
    if base_path not in sys.path:
        sys.path.insert(0, base_path)

    os.environ["STREAMLIT_BROWSER_GATHER_USAGE_STATS"] = "false"

    sys.argv = [
        "streamlit",
        "run",
        "app.py",
        "--server.headless=true",
        "--server.port=8501",
        "--server.address=127.0.0.1",
        "--global.developmentMode=false",
    ]
    stcli.main()


if __name__ == "__main__":
    start_streamlit()