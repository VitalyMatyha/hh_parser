import json
from typing import List


class FileWorker:
    def __init__(self, filename: str):
        self.filename = filename

    def save(self, data: List[dict]):
        with open(self.filename, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=2)

    def load(self) -> List[dict]:
        with open(self.filename, "r", encoding="utf-8") as file:
            return json.load(file)
