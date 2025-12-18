import pytest
from unittest.mock import patch, MagicMock
from src.hh import HH
from src.file_worker import FileWorker
from src.vacancy import Vacancy

@pytest.fixture
def file_worker(tmp_path):
    file_path = tmp_path / "vacancies.json"
    return FileWorker(file_path)

def test_load_vacancies(file_worker):
    hh = HH(file_worker)

    mock_response = MagicMock()
    mock_response.json.return_value = {
        "items": [
            {"name": "Python Developer", "salary": {"from": 100000, "to": 150000, "currency": "RUR"}}
        ]
    }
    mock_response.raise_for_status.return_value = None

    with patch("requests.get", return_value=mock_response):
        vacancies = hh.load_vacancies("python")

    # Проверяем, что все объекты Vacancy
    assert all(isinstance(v, Vacancy) for v in vacancies)

def test_hh_load_vacancies(monkeypatch):
    class DummyFileWorker:
        def save(self, data):
            self.saved = data

    file_worker = DummyFileWorker()
    hh = HH(file_worker)

    def fake_get(*args, **kwargs):
        class FakeResponse:
            def json(self):
                return {"items": [{"id": "1", "name": "Test Vacancy"}]}
            def raise_for_status(self):
                pass
        return FakeResponse()

    monkeypatch.setattr("requests.get", fake_get)

    vacancies = hh.load_vacancies("Python")
    assert all(isinstance(v, Vacancy) for v in vacancies)
