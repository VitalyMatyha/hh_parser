class Vacancy:
    def __init__(self, title, salary_from, salary_to, url):
        self.title = title
        self.salary_from = salary_from
        self.salary_to = salary_to
        self.url = url

    def __str__(self):
        return f"{self.title} | {self.salary_from}-{self.salary_to} | {self.url}"


