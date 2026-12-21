import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from simcaja.parametros import EJEMPLO, cargar_datos, cargar_legales  # noqa: E402


@pytest.fixture
def legales():
    return cargar_legales()


@pytest.fixture
def ejemplo():
    return cargar_datos(EJEMPLO)[0]
