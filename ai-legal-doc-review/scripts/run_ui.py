"""scripts/run_ui.py — Start the Streamlit UI"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UI_PATH = ROOT / "frontend" / "app.py"

if __name__ == "__main__":
    subprocess.run(
        [
            sys.executable, "-m", "streamlit", "run",
            str(UI_PATH),
            "--server.port", "8501",
            "--server.address", "localhost",
            "--browser.gatherUsageStats", "false",
        ]
    )
