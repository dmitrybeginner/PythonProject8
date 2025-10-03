import pytest
import os
from unittest.mock import Mock

from src.vacancy import Vacancy
from src.saver import JSONSaver, CSVSaver
from src.api import HeadHunterAPI


@pytest.fixture
def hh_vacancy_dict():
    """Фикстура, возвращающая словарь с данными о вакансии, имитирующий ответ от HH.ru."""
    return {
        'id': '1003',
        'name': 'Data Scientist',
        'alternate_url': 'http://example.com/1003',
        'salary': {'from': 250000, 'to': 300000, 'currency': 'RUR'},
        'snippet': {
            'requirement': 'Опыт в Машинном обучении.',
            'responsibility': 'Разработка моделей.'
        }
    }


@pytest.fixture
def sample_vacancy_1():
    """Фикстура для первого экземпляра Vacancy."""
    return Vacancy(
        vacancy_id="1001",
        name="Python Developer",
        url="http://example.com/1001",
        salary_from=150000,
        salary_to=200000,
        description="Требуется опыт работы с Django."
    )


@pytest.fixture
def sample_vacancy_2():
    """Фикстура для второго экземпляра Vacancy с меньшей зарплатой."""
    return Vacancy(
        vacancy_id="1002",
        name="Junior Python Developer",
        url="http://example.com/1002",
        salary_from=80000,
        salary_to=100000,
        description="Можно без опыта, но с желанием учиться."
    )


@pytest.fixture
def temp_json_saver(tmp_path):
    """
    Фикстура, создающая экземпляр JSONSaver с временным файлом.
    После выполнения теста временный файл удаляется.
    """
    temp_file = tmp_path / "vacancies.json"
    saver = JSONSaver(file_path=str(temp_file))
    yield saver
    if os.path.exists(temp_file):
        os.remove(temp_file)


@pytest.fixture
def temp_csv_saver(tmp_path):
    """
    Фикстура, создающая экземпляр CSVSaver с временным файлом.
    После выполнения теста временный файл удаляется.
    """
    temp_file = tmp_path / "vacancies.csv"
    saver = CSVSaver(file_path=str(temp_file))
    yield saver
    if os.path.exists(temp_file):
        os.remove(temp_file)


@pytest.fixture
def mock_api(mocker):
    """Фикстура для мока HeadHunterAPI."""
    return mocker.Mock(spec=HeadHunterAPI)


@pytest.fixture
def mock_saver(mocker):
    """Фикстура для мока JSONSaver."""
    return mocker.Mock(spec=JSONSaver)
