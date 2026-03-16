"""scripts/run_api.py — Start the Flask REST API"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from config.settings import settings
from backend import create_app

if __name__ == "__main__":
    app = create_app()
    print(f"\n{'='*55}")
    print("  ⚖️  AI Legal Document Review API")
    print(f"  Running on http://{settings.API_HOST}:{settings.API_PORT}")
    print(f"  Swagger Docs: http://localhost:{settings.API_PORT}/docs")
    print(f"  LLM Provider: {settings.LLM_PROVIDER.upper()}")
    print(f"{'='*55}\n")
    app.run(
        host=settings.API_HOST,
        port=settings.API_PORT,
        debug=False,          # Disabled to prevent watchdog restarts mid-request
        threaded=True,        # Handle multiple requests concurrently
        use_reloader=False,   # Prevent double-loading
    )