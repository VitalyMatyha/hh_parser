from typing import List

import requests

from src.parser import Parser
from src.vacancy import Vacancy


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

    def load_vacancies(self, keyword: str) -> List[Vacancy]:
        self.params["text"] = keyword
        self.params["page"] = 0
        vacancies: List[Vacancy] = []

        while self.params["page"] < 5:
            response = requests.get(
                self.url,
                headers=self.headers,
                params=self.params
            )

            if response.status_code != 200:
                break

            data = response.json()

            for item in data.get("items", []):
                vacancies.append(Vacancy.from_hh(item))

            self.params["page"] += 1

        self.file_worker.save([v.__dict__ for v in vacancies])
        return vacancies
