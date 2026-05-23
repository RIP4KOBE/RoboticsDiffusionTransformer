import importlib
import sys
from pathlib import Path


RDT_ROOT = Path(__file__).resolve().parents[1]
if str(RDT_ROOT) not in sys.path:
    sys.path.insert(0, str(RDT_ROOT))


def test_image_corrupt_imports_with_numpy_2():
    module = importlib.import_module("train.image_corrupt")
    assert callable(module.image_corrupt)
