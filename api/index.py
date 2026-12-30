import sys
from pathlib import Path

# Adiciona o diretório backend ao path do python
backend_path = Path(__file__).resolve().parent.parent / "backend"
sys.path.append(str(backend_path))

from app.main import app  # noqa: E402, F401
