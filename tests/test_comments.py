import pytest
import allure
import random
from src.services.comments_service import CommentsService
import logging

logger = logging.getLogger(__name__)

@allure.suite("Тестирование Комментариев (Comments)")
class TestComments:

    @pytest.fixture(autouse=True)
    def setup(self):
        self.service = CommentsService()

    @allure.title("GET: Комментарии с фильтрацией по postId {post_id}")
    @pytest.mark.parametrize("post_id", [1, 2])
    def test_get_comments_by_post_id(self, post_id):
        response = self.service.get_by_post_id(post_id)
        assert response.status_code == 200
        filtered_comments = response.json()

        assert isinstance(filtered_comments, list)
        if filtered_comments:
            for comment in filtered_comments:
                assert comment["postId"] == post_id
                assert "name" in comment
                assert "email" in comment
                assert "body" in comment

    @allure.title("GET: Получение комментария с ID {comment_id}")
    @pytest.mark.parametrize("comment_id", [1, 61])
    def test_get_comment_by_id(self, comment_id):
        response = self.service.get_by_id(comment_id)
        assert response.status_code == 200

        comment_data = response.json()
        assert comment_data["id"] == comment_id
        assert "name" in comment_data
        assert "email" in comment_data
        assert "body" in comment_data
        assert "postId" in comment_data

    @allure.title("POST: Создание нового комментария")
    def test_create_comment(self):
        payload = {
            "name": "Example",
            "email": f"test_{random.randint(1, 999)}@example.com",
            "body": "Example comment body",
            "postId": 1
        }
        response = self.service.create(payload)
        logger.info(response.json())

        assert response.status_code == 201
        created_comment = response.json()

        for key, value in payload.items():
            assert created_comment[key] == value
        assert "id" in created_comment

    @allure.title("PUT: Обновление комментария {comment_id}")
    @pytest.mark.parametrize("comment_id", [1, 64])
    def test_update_comment(self, comment_id):
        payload = {
            "id": comment_id,
            "name": "Updated Name",
            "email": "updated@example.com",
            "body": "Updated comment body content",
            "postId": 1
        }
        response = self.service.update(comment_id, payload)
        logger.info(response.json())

        assert response.status_code == 200
        updated_comment = response.json()

        for key, value in payload.items():
            assert updated_comment[key] == value

    @allure.title("DELETE: Удаление комментария {comment_id}")
    @pytest.mark.parametrize("comment_id", [1, 71])
    def test_delete_comment(self, comment_id):
        response = self.service.delete(comment_id)
        assert response.status_code == 200
        assert not response.content or response.json() == {}
