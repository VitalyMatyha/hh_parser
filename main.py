from src.hh import HH
from src.file_worker import FileWorker


def main():
    keyword = input("Введите ключевое слово для поиска вакансий: ")

    file_worker = FileWorker("data/vacancies.json")
    hh = HH(file_worker)

    vacancies = hh.load_vacancies(keyword)

    print(f"\nНайдено вакансий: {len(vacancies)}\n")

    for vacancy in vacancies[:10]:
        print(vacancy)


if __name__ == "__main__":
    main()
