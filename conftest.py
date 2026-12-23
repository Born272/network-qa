# Добавляет корень репозитория в sys.path, чтобы тесты видели пакет net_checks.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
