import requests
from typing import List, Dict

from src.parser import Parser


class HH(Parser):
    """
    Класс для работы с API HeadHunter
    """

    def __init__(self, file_worker):
        super().__init__(file_worker)
        self.url = "https://api.hh.ru/vacancies"
        self.headers = {"User-Agent": "HH-Parser"}
        self.params = {
            "text": "",
            "page": 0,
            "per_page": 100
        }

    def load_vacancies(self, keyword: str) -> List[Dict]:
        self.params["text"] = keyword
        self.params["page"] = 0
        vacancies: List[Dict] = []

        while self.params["page"] < 5:
            response = requests.get(
                self.url,
                headers=self.headers,
                params=self.params
            )

            if response.status_code != 200:
                break

            data = response.json()
            vacancies.extend(data.get("items", []))
            self.params["page"] += 1

        self.file_worker.save(vacancies)
        return vacancies
