
from src.api import HeadHunterAPI
from src.saver import JSONSaver
from src.vacancy import Vacancy
from src.utils import print_vacancies

def user_interaction():
    """Основная функция для взаимодействия с пользователем."""
    hh_api = HeadHunterAPI()
    json_saver = JSONSaver()

    while True:
        print("\nГлавное меню:")
        print("1. Найти и сохранить вакансии")
        print("2. Показать сохраненные вакансии")
        print("3. Выйти")
        choice = input("Выберите действие: ")

        if choice == '1':
            search_query = input("Введите поисковый запрос (например, 'Python разработчик'): ")
            print("\nИдет поиск вакансий...")
            hh_vacancies_raw = hh_api.get_vacancies(search_query)
            vacancies_list = Vacancy.cast_to_object_list(hh_vacancies_raw)

            if not vacancies_list:
                print("По вашему запросу ничего не найдено.")
                continue

            for vacancy in vacancies_list:
                json_saver.add_vacancy(vacancy)
            
            print(f"Найдено и сохранено {len(vacancies_list)} вакансий.")

        elif choice == '2':
            while True:
                print("\nМеню сохраненных вакансий:")
                print("1. Показать все")
                print("2. Показать топ N по зарплате")
                print("3. Фильтровать по ключевому слову в описании")
                print("4. Фильтровать по минимальной зарплате")
                print("5. Вернуться в главное меню")
                sub_choice = input("Выберите действие: ")

                if sub_choice == '1':
                    all_vacancies = json_saver.get_vacancies()
                    print_vacancies(all_vacancies)

                elif sub_choice == '2':
                    try:
                        top_n = int(input("Введите количество вакансий для вывода в топ N: "))
                        all_vacancies = json_saver.get_vacancies()
                        # Сортировка в обратном порядке, так как __lt__ реализован для <
                        sorted_vacancies = sorted(all_vacancies, reverse=True)
                        print_vacancies(sorted_vacancies[:top_n])
                    except ValueError:
                        print("Ошибка: введите число.")

                elif sub_choice == '3':
                    keyword = input("Введите ключевое слово для фильтрации по описанию: ")
                    filtered_vacancies = json_saver.get_vacancies(criteria={'description': keyword})
                    print_vacancies(filtered_vacancies)

                elif sub_choice == '4':
                    try:
                        min_salary = int(input("Введите минимальную зарплату: "))
                        filtered_vacancies = json_saver.get_vacancies(criteria={'salary_from': min_salary})
                        print_vacancies(filtered_vacancies)
                    except ValueError:
                        print("Ошибка: введите число.")

                elif sub_choice == '5':
                    break
                else:
                    print("Неверный выбор, попробуйте снова.")

        elif choice == '3':
            print("Выход из программы.")
            break
        else:
            print("Неверный выбор, попробуйте снова.")

if __name__ == "__main__":
    user_interaction()
