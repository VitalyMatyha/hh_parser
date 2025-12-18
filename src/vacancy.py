from typing import Optional


class Vacancy:
    """
    Класс для представления вакансии
    """

    def __init__(
        self,
        title: str,
        salary_from: Optional[int],
        salary_to: Optional[int],
        url: str
    ):
        self.title = title
        self.salary_from = salary_from
        self.salary_to = salary_to
        self.url = url

    def __str__(self) -> str:
        salary = f"{self.salary_from} - {self.salary_to}" if self.salary_from or self.salary_to else "Не указана"
        return f"{self.title} | Зарплата: {salary} | {self.url}"
