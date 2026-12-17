import os
import sys
from pathlib import Path

# las páginas muestran las cuentas como ecuaciones (LaTeX); los tests de pantalla buscan los números en texto plano
os.environ["APP_ECUACIONES"] = "0"

sys.path.insert(0, str(Path(__file__).parent))
