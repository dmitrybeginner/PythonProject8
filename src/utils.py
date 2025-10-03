from src.vacancy import Vacancy

def print_vacancies(vacancies: list[Vacancy]):
    """Выводит список вакансий в отформатированном виде."""
    if not vacancies:
        print("Вакансии не найдены.")
        return

    for i, vacancy in enumerate(vacancies, 1):
        salary_from = f"от {vacancy.salary_from}" if vacancy.salary_from else ""
        salary_to = f"до {vacancy.salary_to}" if vacancy.salary_to else ""
        currency = "руб."

        salary_display = f"{salary_from} {salary_to} {currency}".strip()
        if not salary_from and not salary_to:
            salary_display = "Зарплата не указана"

        print(f"{i}. {vacancy.name}")
        print(f"   Зарплата: {salary_display}")
        print(f"   Ссылка: {vacancy.url}")
        print(f"   Описание: {vacancy.description[:100]}..." if vacancy.description else "   Описание: нет")
        print("-" * 20)
