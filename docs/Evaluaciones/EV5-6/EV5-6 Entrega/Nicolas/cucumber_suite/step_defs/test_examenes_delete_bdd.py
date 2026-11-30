from pathlib import Path

from pytest_bdd import scenarios

FEATURES = Path(__file__).resolve().parent.parent / "features"
scenarios(FEATURES / "examenes_delete.feature")