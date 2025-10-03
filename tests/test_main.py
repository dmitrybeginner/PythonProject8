import pytest
from unittest.mock import patch, MagicMock
from main import user_interaction
from src.vacancy import Vacancy

@pytest.fixture
def mock_api(mocker):
    """Mock for HeadHunterAPI."""
    mock = mocker.patch('main.HeadHunterAPI', autospec=True)
    mock.return_value.get_vacancies.return_value = [
        {'id': '1', 'name': 'Python Dev', 'salary': {'from': 100}, 'snippet': {'requirement': '...'}, 'alternate_url': 'http://a.com'}
    ]
    return mock

@pytest.fixture
def mock_saver(mocker):
    """Mock for JSONSaver."""
    mock = mocker.patch('main.JSONSaver', autospec=True)
    mock.return_value.get_vacancies.return_value = [
        Vacancy('1', 'Python Dev', 'http://a.com', 100, 0, '...')
    ]
    return mock

def test_find_and_save_vacancies(mocker, mock_api, mock_saver):
    """
    Test scenario:
    1. User chooses '1' (Find and save).
    2. Enters search query 'Python'.
    3. Exits with '3'.
    """
    mocker.patch('builtins.input', side_effect=['1', 'Python', '3'])
    mock_print = mocker.patch('builtins.print')

    user_interaction()

    # Check that API was called
    mock_api.return_value.get_vacancies.assert_called_once_with('Python')

    # Check that saver was called
    mock_saver.return_value.add_vacancy.assert_called_once()
    
    # Check output
    mock_print.assert_any_call("Найдено и сохранено 1 вакансий.")

def test_show_all_saved(mocker, mock_api, mock_saver):
    """
    Test scenario:
    1. User chooses '2' (Show saved).
    2. Chooses '1' (Show all).
    3. Returns to main menu with '4'.
    4. Exits with '3'.
    """
    mocker.patch('builtins.input', side_effect=['2', '1', '5', '3'])
    mock_print_vacancies = mocker.patch('main.print_vacancies')

    user_interaction()

    mock_saver.return_value.get_vacancies.assert_called_once_with()
    mock_print_vacancies.assert_called_once_with([
        Vacancy('1', 'Python Dev', 'http://a.com', 100, 0, '...')
    ])

def test_show_top_n(mocker, mock_api, mock_saver):
    """
    Test scenario:
    1. User chooses '2' (Show saved).
    2. Chooses '2' (Top N).
    3. Enters '1'.
    4. Returns to main menu with '4'.
    5. Exits with '3'.
    """
    mocker.patch('builtins.input', side_effect=['2', '2', '1', '5', '3'])
    mock_print_vacancies = mocker.patch('main.print_vacancies')

    user_interaction()

    mock_saver.return_value.get_vacancies.assert_called_once_with()
    # The mock saver returns one vacancy, so it should be called with a list containing that one
    mock_print_vacancies.assert_called_once()
    assert mock_print_vacancies.call_args[0][0][0]._id == '1'

def test_filter_by_keyword(mocker, mock_api, mock_saver):
    """
    Test scenario:
    1. User chooses '2' (Show saved).
    2. Chooses '3' (Filter).
    3. Enters keyword 'Django'.
    4. Returns to main menu with '4'.
    5. Exits with '3'.
    """
    mocker.patch('builtins.input', side_effect=['2', '3', 'Django', '5', '3'])
    mock_print_vacancies = mocker.patch('main.print_vacancies')

    user_interaction()

    mock_saver.return_value.get_vacancies.assert_called_once_with(criteria={'description': 'Django'})
    mock_print_vacancies.assert_called_once()

def test_exit_program(mocker, mock_api, mock_saver):
    """Test exiting the program."""
    mocker.patch('builtins.input', return_value='3')
    mock_print = mocker.patch('builtins.print')
    
    user_interaction()

    mock_print.assert_any_call("Выход из программы.")

def test_invalid_main_menu_choice(mocker, mock_api, mock_saver):
    """Test invalid input in the main menu."""
    mocker.patch('builtins.input', side_effect=['invalid', '3'])
    mock_print = mocker.patch('builtins.print')

    user_interaction()

    mock_print.assert_any_call("Неверный выбор, попробуйте снова.")

def test_invalid_sub_menu_choice(mocker, mock_api, mock_saver):
    """Test invalid input in the sub menu."""
    mocker.patch('builtins.input', side_effect=['2', 'invalid', '5', '3'])
    mock_print = mocker.patch('builtins.print')

    user_interaction()

    mock_print.assert_any_call("Неверный выбор, попробуйте снова.")
