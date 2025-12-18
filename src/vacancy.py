from typing import Optional, Dict, List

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

    def __repr__(self):
        salary = f"{self.salary_from or '—'}-{self.salary_to or '—'}"
        return f"Vacancy(title={self.title!r}, salary={salary}, url={self.url!r})"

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

    @staticmethod
    def filter_by_salary(vacancies: List["Vacancy"], min_salary: int) -> List["Vacancy"]:
        """
        Фильтрация вакансий по минимальной зарплате
        """
        result = []

        for vacancy in vacancies:
            salary = vacancy.salary_from or vacancy.salary_to
            if salary and salary >= min_salary:
                result.append(vacancy)

        return result

    @staticmethod
    def sort_by_salary(vacancies: List["Vacancy"], reverse: bool = True) -> List["Vacancy"]:
        """
        Сортировка вакансий по зарплате
        """
        return sorted(
            vacancies,
            key=lambda v: v.salary_from or v.salary_to or 0,
            reverse=reverse
        )

