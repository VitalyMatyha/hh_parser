from typing import Optional, Dict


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

    @classmethod
    def from_hh(cls, data: Dict) -> "Vacancy":
        """
        Создаёт объект Vacancy из данных HH API
        """
        salary = data.get("salary") or {}

        return cls(
            title=data.get("name"),
            salary_from=salary.get("from"),
            salary_to=salary.get("to"),
            url=data.get("alternate_url")
        )

    def __str__(self) -> str:
        if self.salary_from or self.salary_to:
            salary = f"{self.salary_from or '—'} - {self.salary_to or '—'}"
        else:
            salary = "Не указана"

        return f"{self.title} | Зарплата: {salary} | {self.url}"
