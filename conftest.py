import json
from pathlib import Path

import pytest


@pytest.fixture(scope="session")
def users():
    data_path = Path(__file__).parent / "tests" / "data" / "users.json"
    with data_path.open(encoding="utf-8") as data_file:
        return json.load(data_file)
