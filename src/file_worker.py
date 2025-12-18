import json
from typing import List, Dict


class FileWorker:
    """
    Класс для работы с файлами вакансий
    """

    def __init__(self, filename: str):
        self.filename = filename

    def save(self, data: List[Dict]) -> None:
        """
        Сохраняет список вакансий в JSON-файл
        """
        with open(self.filename, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=2)

    def load(self) -> List[Dict]:
        """
        Загружает вакансии из JSON-файла
        """
        with open(self.filename, "r", encoding="utf-8") as file:
            return json.load(file)
