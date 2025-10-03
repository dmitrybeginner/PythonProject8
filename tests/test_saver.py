import os
from src.vacancy import Vacancy

def test_add_vacancy(temp_json_saver, sample_vacancy_1):
    """Тест добавления вакансии в файл."""
    temp_json_saver.add_vacancy(sample_vacancy_1)
    vacancies = temp_json_saver.get_vacancies()
    assert len(vacancies) == 1
    assert vacancies[0] == sample_vacancy_1

def test_add_duplicate_vacancy(temp_json_saver, sample_vacancy_1):
    """Тест на предотвращение добавления дубликатов."""
    temp_json_saver.add_vacancy(sample_vacancy_1)
    temp_json_saver.add_vacancy(sample_vacancy_1)  # Попытка добавить дубликат
    vacancies = temp_json_saver.get_vacancies()
    assert len(vacancies) == 1

def test_get_vacancies_by_criteria(temp_json_saver, sample_vacancy_1, sample_vacancy_2):
    """Тест получения вакансий по критериям (фильтрация)."""
    temp_json_saver.add_vacancy(sample_vacancy_1)
    temp_json_saver.add_vacancy(sample_vacancy_2)

    # Фильтр по зарплате
    filtered = temp_json_saver.get_vacancies({'salary_from': 100000})
    assert len(filtered) == 1
    assert filtered[0] == sample_vacancy_1

    # Фильтр по ключевому слову в описании
    filtered_by_keyword = temp_json_saver.get_vacancies({'description': 'django'})
    assert len(filtered_by_keyword) == 1
    assert filtered_by_keyword[0] == sample_vacancy_1

def test_delete_vacancy(temp_json_saver, sample_vacancy_1, sample_vacancy_2):
    """Тест удаления вакансии из файла."""
    temp_json_saver.add_vacancy(sample_vacancy_1)
    temp_json_saver.add_vacancy(sample_vacancy_2)
    
    temp_json_saver.delete_vacancy(sample_vacancy_2)
    
    vacancies = temp_json_saver.get_vacancies()
    assert len(vacancies) == 1
    assert vacancies[0] == sample_vacancy_1
    assert vacancies[0] != sample_vacancy_2

def test_file_operations_empty_file(temp_json_saver):
    """Тест поведения на пустом или отсутствующем файле."""
    # Проверка чтения из пустого/несуществующего файла
    assert temp_json_saver.get_vacancies() == []

    # Проверка удаления из пустого файла (не должно вызывать ошибок)
    dummy_vacancy = Vacancy("1", "2", "3", 4, 5, "6")
    temp_json_saver.delete_vacancy(dummy_vacancy)
    assert temp_json_saver.get_vacancies() == []


# --- Тесты для CSVSaver ---

def test_csv_add_vacancy(temp_csv_saver, sample_vacancy_1):
    """Тест добавления вакансии в CSV файл."""
    temp_csv_saver.add_vacancy(sample_vacancy_1)
    vacancies = temp_csv_saver.get_vacancies()
    assert len(vacancies) == 1
    assert vacancies[0] == sample_vacancy_1

def test_csv_add_duplicate_vacancy(temp_csv_saver, sample_vacancy_1):
    """Тест на предотвращение добавления дубликатов в CSV."""
    temp_csv_saver.add_vacancy(sample_vacancy_1)
    temp_csv_saver.add_vacancy(sample_vacancy_1)
    vacancies = temp_csv_saver.get_vacancies()
    assert len(vacancies) == 1

def test_csv_get_vacancies_by_criteria(temp_csv_saver, sample_vacancy_1, sample_vacancy_2):
    """Тест получения вакансий из CSV по критериям."""
    temp_csv_saver.add_vacancy(sample_vacancy_1)
    temp_csv_saver.add_vacancy(sample_vacancy_2)

    filtered = temp_csv_saver.get_vacancies({'salary_from': 100000})
    assert len(filtered) == 1
    assert filtered[0] == sample_vacancy_1

    filtered_by_keyword = temp_csv_saver.get_vacancies({'description': 'django'})
    assert len(filtered_by_keyword) == 1
    assert filtered_by_keyword[0] == sample_vacancy_1

def test_csv_delete_vacancy(temp_csv_saver, sample_vacancy_1, sample_vacancy_2):
    """Тест удаления вакансии из CSV файла."""
    temp_csv_saver.add_vacancy(sample_vacancy_1)
    temp_csv_saver.add_vacancy(sample_vacancy_2)
    
    temp_csv_saver.delete_vacancy(sample_vacancy_2)
    
    vacancies = temp_csv_saver.get_vacancies()
    assert len(vacancies) == 1
    assert vacancies[0] == sample_vacancy_1
    assert vacancies[0] != sample_vacancy_2

def test_csv_file_operations_empty_file(temp_csv_saver):
    """Тест поведения CSVSaver на пустом файле."""
    assert temp_csv_saver.get_vacancies() == []

    dummy_vacancy = Vacancy("1", "2", "3", 4, 5, "6")
    temp_csv_saver.delete_vacancy(dummy_vacancy)
    assert temp_csv_saver.get_vacancies() == []
