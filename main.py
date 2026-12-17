"""Vercel entrypoint: load the FastAPI app defined in app/main.py."""
import importlib.util
import sys
from pathlib import Path

_app_dir = Path(__file__).parent / "app"
sys.path.insert(0, str(_app_dir))
_spec = importlib.util.spec_from_file_location("policy_rag_app", _app_dir / "main.py")
_module = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_module)
app = _module.app
