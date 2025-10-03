import pytest
from unittest.mock import Mock, patch
from src.api import HeadHunterAPI

@pytest.fixture
def mock_requests_get(mocker):
    """Фикстура для мока requests.get."""
    return mocker.patch('requests.get')

def test_get_vacancies_success(mock_requests_get, hh_vacancy_dict):
    """Тест успешного получения списка вакансий."""
    mock_response = Mock()
    mock_response.status_code = 200
    # Имитируем ответ API с одной страницей результатов
    mock_response.json.return_value = {'items': [hh_vacancy_dict], 'page': 0, 'pages': 1}
    mock_requests_get.return_value = mock_response

    hh_api = HeadHunterAPI()
    with patch.object(hh_api, '_HeadHunterAPI__connect', return_value=True) as mock_connect:
        vacancies = hh_api.get_vacancies("Python")
        mock_connect.assert_called_once()
    
    assert len(vacancies) == 1
    assert vacancies[0]['id'] == hh_vacancy_dict['id']
    # Проверяем, что был вызван requests.get с правильными параметрами
    mock_requests_get.assert_called_with(
        "https://api.hh.ru/vacancies",
        headers={"User-Agent": "HH-User-Agent"},
        params={'text': 'Python', 'page': 0, 'per_page': 100}
    )

def test_get_vacancies_connection_error():
    """Тест обработки ошибки соединения при получении вакансий."""
    hh_api = HeadHunterAPI()
    with patch.object(hh_api, '_HeadHunterAPI__connect', return_value=False) as mock_connect:
        vacancies = hh_api.get_vacancies("Python")
        mock_connect.assert_called_once()
        assert vacancies == []

def test_get_vacancies_api_error(mock_requests_get):
    """Тест обработки ошибки от API (не 200 статус-код)."""
    mock_response = Mock()
    mock_response.status_code = 500
    mock_requests_get.return_value = mock_response

    hh_api = HeadHunterAPI()
    with patch.object(hh_api, '_HeadHunterAPI__connect', return_value=True):
        vacancies = hh_api.get_vacancies("Java")
    
    assert vacancies == []

def test_get_vacancies_no_items(mock_requests_get):
    """Тест случая, когда API возвращает пустой список вакансий."""
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.json.return_value = {'items': []}
    mock_requests_get.return_value = mock_response

    hh_api = HeadHunterAPI()
    with patch.object(hh_api, '_HeadHunterAPI__connect', return_value=True):
        vacancies = hh_api.get_vacancies("Rust")
    
    assert vacancies == []
