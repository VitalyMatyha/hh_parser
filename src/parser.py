from abc import ABC, abstractmethod
from typing import List, Dict


class Parser(ABC):
    """
    Абстрактный класс для парсеров вакансий
    """

    def __init__(self, file_worker):
        self.file_worker = file_worker

    @abstractmethod
    def load_vacancies(self, keyword: str) -> List[Dict]:
        """
        Загружает вакансии по ключевому слову
        """
        pass
