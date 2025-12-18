import json
import pytest
from src.file_worker import FileWorker


def test_fileworker_save_load(tmp_path):
    file_path = tmp_path / "test.json"
    fw = FileWorker(file_path)

    data = {"key": "value"}
    fw.save(data)  # save принимает только данные

    with open(file_path, "r", encoding="utf-8") as f:
        loaded = json.load(f)

    assert loaded == data
