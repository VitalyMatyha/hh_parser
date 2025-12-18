import requests
from typing import List

from src.parser import Parser
from src.vacancy import Vacancy
from src.logger import setup_logger


class HH(Parser):
    def __init__(self, file_worker):
        super().__init__(file_worker)
        self.logger = setup_logger(self.__class__.__name__)
        self.url = "https://api.hh.ru/vacancies"
        self.headers = {"User-Agent": "HH-Parser"}
        self.params = {
            "text": "",
            "page": 0,
            "per_page": 100
        }

    def load_vacancies(self, keyword: str) -> List[Vacancy]:
        self.logger.info(f"Начат поиск вакансий по ключевому слову: {keyword}")

        self.params["text"] = keyword
        self.params["page"] = 0
        vacancies: List[Vacancy] = []

        try:
            while self.params["page"] < 5:
                response = requests.get(
                    self.url,
                    headers=self.headers,
                    params=self.params,
                    timeout=10
                )

                response.raise_for_status()

                data = response.json()

                for item in data.get("items", []):
                    vacancies.append(Vacancy.from_hh(item))

                self.params["page"] += 1

        except requests.RequestException as error:
            self.logger.error(f"Ошибка при запросе к HH API: {error}")

        self.file_worker.save([v.__dict__ for v in vacancies])
        self.logger.info(f"Сохранено вакансий: {len(vacancies)}")

        return vacancies

