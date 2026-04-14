from src.services.base_service import BaseService
import allure
import logging

logger = logging.getLogger(__name__)

class TodosService(BaseService):
    def __init__(self):
        super().__init__("/todos")
        self.timeout = 30  # Таймаут 30 секунд

    @allure.step("Получить все Todos")
    def get_all(self):
        """Получить все задачи (без пагинации)"""
        try:
            response = self.request("GET", self.endpoint, timeout=self.timeout)
            logger.info(f"GET {self.base_url}{self.endpoint} — статус: {response.status_code}")
            return response
        except Exception as e:
            logger.error(f"Ошибка при получении всех Todos: {e}")
            raise

    @allure.step("Получить Todos с фильтрацией")
    def get_filtered(self, user_id=None, completed=None):
        """
        Получить Todos с фильтрацией по userId и/или completed

        Args:
            user_id: ID пользователя (опционально)
            completed: статус выполнения (True/False, опционально)
        """
        params = {}
        if user_id is not None:
            params["userId"] = user_id
        if completed is not None:
            params["completed"] = str(completed).lower()

        try:
            response = self.request(
                "GET",
                self.endpoint,
                params=params,
                timeout=self.timeout
            )
            logger.info(f"GET {self.base_url}{self.endpoint} с параметрами {params} — статус: {response.status_code}")
            return response
        except Exception as e:
            logger.error(f"Ошибка при фильтрации Todos с параметрами {params}: {e}")
            raise

    @allure.step("Получить Todo по ID")
    def get_by_id(self, todo_id):
        """Получить задачу по её ID"""
        try:
            response = self.request("GET", f"{self.endpoint}/{todo_id}", timeout=self.timeout)
            logger.info(f"GET {self.base_url}{self.endpoint}/{todo_id} — статус: {response.status_code}")
            return response
        except Exception as e:
            logger.error(f"Ошибка при получении Todo {todo_id}: {e}")
            raise

    @allure.step("Создать новый Todo")
    def create(self, payload):
        """Создать новую задачу"""
        try:
            response = self.request("POST", self.endpoint, json=payload, timeout=self.timeout)
            logger.info(f"POST {self.base_url}{self.endpoint} — статус: {response.status_code}")
            return response
        except Exception as e:
            logger.error(f"Ошибка при создании Todo: {e}")
            raise

    @allure.step("Обновить Todo")
    def update(self, todo_id, payload):
        """Полное обновление задачи"""
        try:
            response = self.request(
                "PUT",
                f"{self.endpoint}/{todo_id}",
                json=payload,
                timeout=self.timeout
            )
            logger.info(f"PUT {self.base_url}{self.endpoint}/{todo_id} — статус: {response.status_code}")
            return response
        except Exception as e:
            logger.error(f"Ошибка при обновлении Todo {todo_id}: {e}")
            raise

    @allure.step("Удалить Todo")
    def delete(self, todo_id):
        """Удалить задачу"""
        try:
            response = self.request("DELETE", f"{self.endpoint}/{todo_id}", timeout=self.timeout)
            logger.info(f"DELETE {self.base_url}{self.endpoint}/{todo_id} — статус: {response.status_code}")
            return response
        except Exception as e:
            logger.error(f"Ошибка при удалении Todo {todo_id}: {e}")
            raise
