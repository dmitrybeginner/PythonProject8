from typing import Any

class Vacancy:
    """
    Класс для представления вакансии.
    Поддерживает сравнение по зарплате.
    """
    __slots__ = ('_id', '_name', '_url', '_salary_from', '_salary_to', '_description')

    def __init__(self, vacancy_id: str, name: str, url: str, salary_from: int, salary_to: int, description: str):
        """
        Инициализирует объект вакансии с валидацией данных.
        """
        self._id = self._validate_str(vacancy_id, "")
        self._name = self._validate_str(name, "Без названия")
        self._url = self._validate_str(url, "")
        self._salary_from = self._validate_int(salary_from)
        self._salary_to = self._validate_int(salary_to)
        self._description = self._validate_str(description, "Без описания")

    @property
    def id(self) -> str:
        return self._id

    @property
    def name(self) -> str:
        return self._name

    @property
    def url(self) -> str:
        return self._url

    @property
    def salary_from(self) -> int:
        return self._salary_from

    @property
    def salary_to(self) -> int:
        return self._salary_to

    @property
    def description(self) -> str:
        return self._description

    @staticmethod
    def _validate_str(value: Any, default: str) -> str:
        """Приватный метод для валидации строковых значений."""
        return str(value) if value else default

    @staticmethod
    def _validate_int(value: Any) -> int:
        """Приватный метод для валидации числовых значений (зарплаты)."""
        return int(value) if value else 0

    @classmethod
    def from_hh_dict(cls, vacancy_dict: dict) -> 'Vacancy':
        """
        Создает экземпляр класса Vacancy из словаря, полученного от API hh.ru.
        """
        salary = vacancy_dict.get('salary')
        if salary:
            salary_from = salary.get('from')
            salary_to = salary.get('to')
        else:
            salary_from, salary_to = None, None

        snippet = vacancy_dict.get('snippet', {})
        description = snippet.get('requirement', '')
        if snippet.get('responsibility'):
            description += ' ' + snippet.get('responsibility')

        return cls(
            vacancy_id=vacancy_dict.get('id'),
            name=vacancy_dict.get('name'),
            url=vacancy_dict.get('alternate_url'),
            salary_from=salary_from,
            salary_to=salary_to,
            description=description
        )

    @classmethod
    def cast_to_object_list(cls, vacancies_list: list[dict]) -> list['Vacancy']:
        """
        Преобразует список словарей с данными о вакансиях в список объектов Vacancy.
        """
        return [cls.from_hh_dict(vacancy) for vacancy in vacancies_list]

    def to_dict(self) -> dict:
        """
        Преобразует объект Vacancy в словарь.
        """
        return {
            'id': self._id,
            'name': self._name,
            'url': self._url,
            'salary_from': self._salary_from,
            'salary_to': self._salary_to,
            'description': self._description
        }

    def __repr__(self) -> str:
        """
        Возвращает строковое представление объекта.
        """
        return (f"Vacancy(id='{self._id}', name='{self._name}', url='{self._url}', "
                f"salary_from={self._salary_from}, salary_to={self._salary_to})")

    # Магические методы для сравнения
    def __eq__(self, other: Any) -> bool:
        """Сравнение вакансий по ID."""
        if not isinstance(other, Vacancy):
            return NotImplemented
        return self._id == other._id

    def __lt__(self, other: Any) -> bool:
        """Сравнение вакансий по начальной зарплате."""
        if not isinstance(other, Vacancy):
            return NotImplemented
        return self._salary_from < other._salary_from

    def __le__(self, other: Any) -> bool:
        if not isinstance(other, Vacancy):
            return NotImplemented
        return self._salary_from <= other._salary_from

    def __gt__(self, other: Any) -> bool:
        if not isinstance(other, Vacancy):
            return NotImplemented
        return self._salary_from > other._salary_from

    def __ge__(self, other: Any) -> bool:
        if not isinstance(other, Vacancy):
            return NotImplemented
        return self._salary_from >= other._salary_from

