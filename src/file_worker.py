import json
from typing import List, Dict

from src.logger import setup_logger


class FileWorker:
    def __init__(self, filename: str):
        self.filename = filename
        self.logger = setup_logger(self.__class__.__name__)

    def save(self, data: List[Dict]) -> None:
        try:
            with open(self.filename, "w", encoding="utf-8") as file:
                json.dump(data, file, ensure_ascii=False, indent=2)

            self.logger.info(f"Данные сохранены в файл {self.filename}")

        except IOError as error:
            self.logger.error(f"Ошибка записи файла: {error}")

    def load(self) -> List[Dict]:
        try:
            with open(self.filename, "r", encoding="utf-8") as file:
                return json.load(file)

        except (IOError, json.JSONDecodeError) as error:
            self.logger.error(f"Ошибка чтения файла: {error}")
            return []
