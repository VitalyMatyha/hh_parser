from src.hh import HH
from src.file_worker import FileWorker
from src.vacancy import Vacancy


def main():
    keyword = input("Введите ключевое слово для поиска вакансий: ")
    min_salary = int(input("Введите минимальную зарплату: "))

    file_worker = FileWorker("data/vacancies.json")
    hh = HH(file_worker)

    vacancies = hh.load_vacancies(keyword)

    filtered = Vacancy.filter_by_salary(vacancies, min_salary)
    sorted_vacancies = Vacancy.sort_by_salary(filtered)

    print(f"\nПодходящих вакансий: {len(sorted_vacancies)}\n")

    for vacancy in sorted_vacancies[:10]:
        print(vacancy)


if __name__ == "__main__":
    main()
