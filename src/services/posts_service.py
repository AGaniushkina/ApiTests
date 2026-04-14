from src.services.base_service import BaseService
import allure
import logging

logger = logging.getLogger(__name__)

class PostsService(BaseService):
    def __init__(self):
        super().__init__("/posts")
        self.timeout = 30  # Таймаут 30 секунд

    @allure.step("Получить все посты")
    def get_all(self):
        """Получить все посты (без пагинации)"""
        try:
            response = self.request("GET", self.endpoint, timeout=self.timeout)
            logger.info(f"GET {self.base_url}{self.endpoint} — статус: {response.status_code}")
            return response
        except Exception as e:
            logger.error(f"Ошибка при получении всех постов: {e}")
            raise

    @allure.step("Получить посты с фильтрацией по userId")
    def get_by_user_id(self, user_id):
        """Получить посты конкретного пользователя"""
        params = {"userId": user_id}
        try:
            response = self.request(
                "GET",
                self.endpoint,
                params=params,
                timeout=self.timeout
            )
            logger.info(f"GET {self.base_url}{self.endpoint}?userId={user_id} — статус: {response.status_code}")
            return response
        except Exception as e:
            logger.error(f"Ошибка при фильтрации по userId {user_id}: {e}")
            raise

    @allure.step("Получить пост по ID")
    def get_by_id(self, post_id):
        """Получить пост по его ID"""
        try:
            response = self.request("GET", f"{self.endpoint}/{post_id}", timeout=self.timeout)
            logger.info(f"GET {self.base_url}{self.endpoint}/{post_id} — статус: {response.status_code}")
            return response
        except Exception as e:
            logger.error(f"Ошибка при получении поста {post_id}: {e}")
            raise

    @allure.step("Создать новый пост")
    def create(self, payload):
        """Создать новый пост"""
        try:
            response = self.request("POST", self.endpoint, json=payload, timeout=self.timeout)
            logger.info(f"POST {self.base_url}{self.endpoint} — статус: {response.status_code}")
            return response
        except Exception as e:
            logger.error(f"Ошибка при создании поста: {e}")
            raise

    @allure.step("Обновить пост")
    def update(self, post_id, payload):
        """Полное обновление поста"""
        try:
            response = self.request(
                "PUT",
                f"{self.endpoint}/{post_id}",
                json=payload,
                timeout=self.timeout
            )
            logger.info(f"PUT {self.base_url}{self.endpoint}/{post_id} — статус: {response.status_code}")
            return response
        except Exception as e:
            logger.error(f"Ошибка при обновлении поста {post_id}: {e}")
            raise

    @allure.step("Удалить пост")
    def delete(self, post_id):
        """Удалить пост"""
        try:
            response = self.request("DELETE", f"{self.endpoint}/{post_id}", timeout=self.timeout)
            logger.info(f"DELETE {self.base_url}{self.endpoint}/{post_id} — статус: {response.status_code}")
            return response
        except Exception as e:
            logger.error(f"Ошибка при удалении поста {post_id}: {e}")
            raise
