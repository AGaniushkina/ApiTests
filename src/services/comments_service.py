from src.services.base_service import BaseService
import allure
import logging

logger = logging.getLogger(__name__)

class CommentsService(BaseService):
    def __init__(self):
        super().__init__("/comments")
        self.timeout = 30  # 30 секунд таймаут

    @allure.step("Получить все комментарии")
    def get_all(self):
        """Получить все комментарии (без пагинации и поиска)"""
        try:
            response = self.request("GET", self.endpoint, timeout=self.timeout)
            logger.info(f"GET {self.base_url}{self.endpoint} — статус: {response.status_code}")
            return response
        except Exception as e:
            logger.error(f"Ошибка при получении всех комментариев: {e}")
            raise

    @allure.step("Получить комментарии с фильтрацией по postId")
    def get_by_post_id(self, post_id):
        """Получить комментарии для конкретного поста"""
        params = {"postId": post_id}
        try:
            response = self.request(
                "GET",
                self.endpoint,
                params=params,
                timeout=self.timeout
            )
            logger.info(f"GET {self.base_url}{self.endpoint}?postId={post_id} — статус: {response.status_code}")
            return response
        except Exception as e:
            logger.error(f"Ошибка при фильтрации по postId {post_id}: {e}")
            raise

    @allure.step("Получить комментарий по ID")
    def get_by_id(self, comment_id):
        """Получить комментарий по его ID"""
        try:
            response = self.request("GET", f"{self.endpoint}/{comment_id}", timeout=self.timeout)
            logger.info(f"GET {self.base_url}{self.endpoint}/{comment_id} — статус: {response.status_code}")
            return response
        except Exception as e:
            logger.error(f"Ошибка при получении комментария {comment_id}: {e}")
            raise

    @allure.step("Создать новый комментарий")
    def create(self, payload):
        """Создать новый комментарий"""
        try:
            response = self.request("POST", self.endpoint, json=payload, timeout=self.timeout)
            logger.info(f"POST {self.base_url}{self.endpoint} — статус: {response.status_code}")
            return response
        except Exception as e:
            logger.error(f"Ошибка при создании комментария: {e}")
            raise

    @allure.step("Обновить комментарий")
    def update(self, comment_id, payload):
        """Полное обновление комментария"""
        try:
            response = self.request(
                "PUT",
                f"{self.endpoint}/{comment_id}",
                json=payload,
                timeout=self.timeout
            )
            logger.info(f"PUT {self.base_url}{self.endpoint}/{comment_id} — статус: {response.status_code}")
            return response
        except Exception as e:
            logger.error(f"Ошибка при обновлении комментария {comment_id}: {e}")
            raise

    @allure.step("Удалить комментарий")
    def delete(self, comment_id):
        """Удалить комментарий"""
        try:
            response = self.request("DELETE", f"{self.endpoint}/{comment_id}", timeout=self.timeout)
            logger.info(f"DELETE {self.base_url}{self.endpoint}/{comment_id} — статус: {response.status_code}")
            return response
        except Exception as e:
            logger.error(f"Ошибка при удалении комментария {comment_id}: {e}")
            raise
