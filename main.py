"""Vercel entrypoint: expose the FastAPI app defined in app/main.py."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / "app"))
from main import app  # noqa: F401,E402
