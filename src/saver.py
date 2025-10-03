import json
import os
import csv
from abc import ABC, abstractmethod
from typing import Any

from src.vacancy import Vacancy


class DataSaver(ABC):
    """
    Абстрактный класс для работы с файлами вакансий.
    """

    @abstractmethod
    def add_vacancy(self, vacancy: Vacancy):
        """Добавляет вакансию в файл."""
        pass

    @abstractmethod
    def get_vacancies(self, criteria: dict) -> list[Vacancy]:
        """Получает список вакансий из файла по критериям."""
        pass

    @abstractmethod
    def delete_vacancy(self, vacancy: Vacancy):
        """Удаляет вакансию из файла."""
        pass


class JSONSaver(DataSaver):
    """
    Класс для сохранения информации о вакансиях в JSON-файл.
    """

    def __init__(self, file_path: str = "data/vacancies.json"):
        """
        Инициализирует экземпляр JSONSaver, проверяет наличие директории.
        :param file_path: Путь к файлу.
        """
        self.__file_path = file_path
        self.__ensure_directory_exists()

    def __ensure_directory_exists(self):
        """Приватный метод для проверки и создания директории, если она не существует."""
        directory = os.path.dirname(self.__file_path)
        if directory and not os.path.exists(directory):
            os.makedirs(directory)

    def __read_file(self) -> list[dict]:
        """Приватный метод для чтения данных из JSON-файла."""
        if not os.path.exists(self.__file_path) or os.path.getsize(self.__file_path) == 0:
            return []
        try:
            with open(self.__file_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except json.JSONDecodeError:
            return []

    def __write_file(self, data: list[dict]):
        """Приватный метод для записи данных в JSON-файл."""
        with open(self.__file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=4)

    def add_vacancy(self, vacancy: Vacancy):
        """
        Добавляет вакансию в файл. Существующие вакансии с тем же id не дублируются.
        """
        vacancies = self.__read_file()
        vacancy_dict = vacancy.to_dict()

        if not any(v['id'] == vacancy.to_dict()['id'] for v in vacancies):
            vacancies.append(vacancy_dict)
            self.__write_file(vacancies)

    def get_vacancies(self, criteria: dict = None) -> list[Vacancy]:
        """
        Получает список вакансий из файла. Поддерживает фильтрацию по критериям.
        Пример критерия: {'salary_from': 100000}
        """
        vacancies_data = self.__read_file()
        if not criteria:
            return Vacancy.cast_to_object_list(vacancies_data)

        filtered_vacancies = []
        for vacancy_data in vacancies_data:
            match = True
            for key, value in criteria.items():
                # Простой пример фильтрации: поиск по вхождению для строк и точное совпадение для чисел
                if key in vacancy_data:
                    if isinstance(value, str) and value.lower() not in str(vacancy_data[key]).lower():
                        match = False
                        break
                    elif isinstance(value, int) and int(vacancy_data.get(key, 0)) < value:
                        match = False
                        break
                else:
                    match = False
                    break
            if match:
                filtered_vacancies.append(vacancy_data)

        return Vacancy.cast_to_object_list(filtered_vacancies)

    def delete_vacancy(self, vacancy: Vacancy):
        """
        Удаляет вакансию из файла по ее ID.
        """
        vacancies = self.__read_file()
        vacancies_to_keep = [v for v in vacancies if v['id'] != vacancy.to_dict()['id']]

        if len(vacancies) != len(vacancies_to_keep):
            self.__write_file(vacancies_to_keep)

class CSVSaver(DataSaver):
    """
    Класс для сохранения информации о вакансиях в CSV-файл.
    """
    _HEADERS = ['id', 'name', 'url', 'salary_from', 'salary_to', 'description']

    def __init__(self, file_path: str = "data/vacancies.csv"):
        """
        Инициализирует экземпляр CSVSaver, проверяет наличие директории.
        :param file_path: Путь к файлу.
        """
        self.__file_path = file_path
        self.__ensure_directory_exists()

    def __ensure_directory_exists(self):
        """Приватный метод для проверки и создания директории, если она не существует."""
        directory = os.path.dirname(self.__file_path)
        if directory and not os.path.exists(directory):
            os.makedirs(directory)

    def __read_file(self) -> list[dict]:
        """Приватный метод для чтения данных из CSV-файла."""
        if not os.path.exists(self.__file_path) or os.path.getsize(self.__file_path) == 0:
            return []
        try:
            with open(self.__file_path, 'r', encoding='utf-8', newline='') as f:
                reader = csv.DictReader(f)
                data = []
                for row in reader:
                    row['salary_from'] = int(row['salary_from']) if row.get('salary_from') else 0
                    row['salary_to'] = int(row['salary_to']) if row.get('salary_to') else 0
                    data.append(row)
                return data
        except (IOError, csv.Error):
            return []

    def __write_file(self, data: list[dict]):
        """Приватный метод для записи данных в CSV-файл."""
        with open(self.__file_path, 'w', encoding='utf-8', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=self._HEADERS)
            writer.writeheader()
            writer.writerows(data)

    def add_vacancy(self, vacancy: Vacancy):
        """
        Добавляет вакансию в файл. Существующие вакансии с тем же id не дублируются.
        """
        vacancies = self.__read_file()
        vacancy_dict = vacancy.to_dict()

        if not any(v['id'] == vacancy_dict['id'] for v in vacancies):
            vacancies.append(vacancy_dict)
            self.__write_file(vacancies)

    def get_vacancies(self, criteria: dict = None) -> list[Vacancy]:
        """
        Получает список вакансий из файла. Поддерживает фильтрацию по критериям.
        """
        vacancies_data = self.__read_file()
        if not criteria:
            return Vacancy.cast_to_object_list(vacancies_data)

        filtered_vacancies = []
        for vacancy_data in vacancies_data:
            match = True
            for key, value in criteria.items():
                if key in vacancy_data:
                    if isinstance(value, str) and value.lower() not in str(vacancy_data[key]).lower():
                        match = False
                        break
                    elif isinstance(value, int) and int(vacancy_data.get(key, 0)) < value:
                        match = False
                        break
                else:
                    match = False
                    break
            if match:
                filtered_vacancies.append(vacancy_data)

        return Vacancy.cast_to_object_list(filtered_vacancies)

    def delete_vacancy(self, vacancy: Vacancy):
        """
        Удаляет вакансию из файла по ее ID.
        """
        vacancies = self.__read_file()
        vacancy_id_to_delete = vacancy.to_dict()['id']
        vacancies_to_keep = [v for v in vacancies if v['id'] != vacancy_id_to_delete]

        if len(vacancies) != len(vacancies_to_keep):
            self.__write_file(vacancies_to_keep)
