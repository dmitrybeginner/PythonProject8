from abc import ABC, abstractmethod
import requests


class VacancyAPI(ABC):
    """
    Абстрактный класс для работы с API сайтов с вакансиями.
    """

    @abstractmethod
    def get_vacancies(self, search_keyword: str) -> list:
        """
        Метод для получения списка вакансий по ключевому слову.
        """
        pass


class HeadHunterAPI(VacancyAPI):
    """
    Класс для работы с API HeadHunter.
    """
    def __init__(self):
        """
        Инициализирует URL, заголовки и параметры для запросов.
        """
        self.__base_url = "https://api.hh.ru"
        self.__vacancies_url = f"{self.__base_url}/vacancies"
        self.__headers = {"User-Agent": "HH-User-Agent"}
        self.__params = {"text": "", "page": 0, "per_page": 100}

    def __connect(self) -> bool:
        """
        Проверяет соединение с API.
        Возвращает True в случае успеха (статус-код 200).
        """
        response = requests.get(self.__base_url, headers=self.__headers)
        return response.status_code == 200

    def get_vacancies(self, search_keyword: str) -> list:
        """Метод для получения вакансий с hh.ru."""
        if not self.__connect():
            print("Ошибка: не удалось подключиться к API HeadHunter.")
            return []

        self.__params['text'] = search_keyword
        self.__params['page'] = 0
        vacancies = []

        while True:
            response = requests.get(self.__vacancies_url, headers=self.__headers, params=self.__params)

            if response.status_code != 200:
                print(f"Ошибка при запросе к API: {response.status_code}")
                break
            
            try:
                data = response.json()
            except ValueError:
                print(f"Ошибка: не удалось декодировать JSON. Ответ: {response.text}")
                break

            items = data.get("items", [])
            if not items:
                break

            vacancies.extend(items)

            current_page = data.get('page', 0)
            total_pages = data.get('pages', 0)

            if current_page >= total_pages - 1:
                break

            self.__params['page'] += 1
        
        return vacancies
