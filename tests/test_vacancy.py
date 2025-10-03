from src.vacancy import Vacancy

def test_vacancy_initialization(sample_vacancy_1):
    """Тест инициализации объекта Vacancy с корректными данными."""
    assert sample_vacancy_1._id == "1001"
    assert sample_vacancy_1._name == "Python Developer"
    assert sample_vacancy_1._url == "http://example.com/1001"
    assert sample_vacancy_1._salary_from == 150000
    assert sample_vacancy_1._salary_to == 200000
    assert sample_vacancy_1._description == "Требуется опыт работы с Django."

def test_vacancy_initialization_with_defaults():
    """Тест инициализации с неполными данными для проверки значений по умолчанию."""
    vacancy = Vacancy("1005", "Test", "http://test.com", None, None, None)
    assert vacancy._salary_from == 0
    assert vacancy._salary_to == 0
    assert vacancy._description == "Без описания"

def test_vacancy_comparison(sample_vacancy_1, sample_vacancy_2):
    """Тест магических методов сравнения по зарплате."""
    assert sample_vacancy_1 > sample_vacancy_2
    assert sample_vacancy_2 < sample_vacancy_1
    assert sample_vacancy_1 >= sample_vacancy_2
    assert sample_vacancy_2 <= sample_vacancy_1
    
    # Проверка на равенство по ID
    same_id_vacancy = Vacancy("1001", "Another Developer", "http://a.com", 10, 20, "desc")
    assert sample_vacancy_1 == same_id_vacancy
    assert sample_vacancy_1 != sample_vacancy_2

def test_from_hh_dict(hh_vacancy_dict):
    """Тест создания объекта Vacancy из словаря HH.ru."""
    vacancy = Vacancy.from_hh_dict(hh_vacancy_dict)
    assert vacancy._id == '1003'
    assert vacancy._name == 'Data Scientist'
    assert vacancy._salary_from == 250000
    assert 'Машинном обучении' in vacancy._description
    assert 'Разработка моделей' in vacancy._description

def test_from_hh_dict_no_salary():
    """Тест создания объекта из словаря HH.ru без информации о зарплате."""
    no_salary_dict = {
        'id': '1004',
        'name': 'Intern',
        'alternate_url': 'http://example.com/1004',
        'salary': None,
        'snippet': {'requirement': 'Студент'}
    }
    vacancy = Vacancy.from_hh_dict(no_salary_dict)
    assert vacancy._salary_from == 0
    assert vacancy._salary_to == 0

def test_to_dict(sample_vacancy_1):
    """Тест преобразования объекта Vacancy в словарь."""
    vacancy_dict = sample_vacancy_1.to_dict()
    assert isinstance(vacancy_dict, dict)
    assert vacancy_dict['id'] == "1001"
    assert vacancy_dict['name'] == "Python Developer"
    assert vacancy_dict['salary_from'] == 150000

def test_cast_to_object_list(hh_vacancy_dict):
    """Тест преобразования списка словарей в список объектов Vacancy."""
    vacancies_list = [hh_vacancy_dict, hh_vacancy_dict]
    object_list = Vacancy.cast_to_object_list(vacancies_list)
    assert len(object_list) == 2
    assert isinstance(object_list[0], Vacancy)
    assert object_list[0]._id == '1003'
