import pytest
import allure
from requests import Session
import logging

from config.config import Config

logger = logging.getLogger(__name__)

@allure.suite("Тестирование Постов (Posts) — JSONPlaceholder")
class TestJsonPlaceholderPosts:

    @pytest.fixture(autouse=True)
    def setup(self):
        self.session = Session()
        self.base_url = Config.BASE_URL

    @allure.title("GET: Получение списка всех постов")
    def test_get_all_posts(self):
        response = self.session.get(f"{self.base_url}/posts")
        assert response.status_code == 200
        posts = response.json()
        assert isinstance(posts, list)
        assert len(posts) > 0  # проверяем, что список не пустой

    @allure.title("GET: Получение постов с фильтром по userId")
    @pytest.mark.parametrize("user_id", [1, 2])
    def test_get_posts_by_user_id(self, user_id):
        response = self.session.get(f"{self.base_url}/posts?userId={user_id}")
        assert response.status_code == 200
        posts = response.json()

        assert isinstance(posts, list)
        if posts:  # если есть посты
            for post in posts:
                assert post["userId"] == user_id
                assert "title" in post
                assert "body" in post

    @allure.title("POST: Создание нового поста")
    def test_create_post(self):
        payload = {
            "title": "New Post Title 1",
            "body": "This is the content of the new post 1...",
            "userId": 1
        }
        response = self.session.post(f"{self.base_url}/posts", json=payload)
        logger.info(response.json())

        assert response.status_code == 201  # JSONPlaceholder возвращает 201 для POST
        created_post = response.json()

        # Проверяем, что возвращённые данные соответствуют отправленным
        for key, value in payload.items():
            assert created_post[key] == value

        # В ответе должен быть ID (но он не сохраняется на сервере)
        assert "id" in created_post

    @allure.title("GET: Получение поста по ID")
    @pytest.mark.parametrize("post_id", [1, 13])
    def test_get_post_by_id(self, post_id):
        response = self.session.get(f"{self.base_url}/posts/{post_id}")
        assert response.status_code == 200

        post_data = response.json()
        assert post_data["id"] == post_id
        assert "title" in post_data
        assert "body" in post_data
        assert "userId" in post_data

    @allure.title("PUT: Обновление поста")
    @pytest.mark.parametrize("post_id", [1])
    def test_update_post(self, post_id):
        payload = {
            "id": post_id,
            "title": "Updated Post Title",
            "body": "Updated post content...",
            "userId": 1
        }
        response = self.session.put(f"{self.base_url}/posts/{post_id}", json=payload)
        logger.info(response.json())

        assert response.status_code == 200
        updated_post = response.json()

        # JSONPlaceholder просто возвращает переданный объект
        for key, value in payload.items():
            assert updated_post[key] == value

    @allure.title("DELETE: Удаление поста")
    @pytest.mark.parametrize("post_id", [23])
    def test_delete_post(self, post_id):
        response = self.session.delete(f"{self.base_url}/posts/{post_id}")
        # JSONPlaceholder всегда возвращает 200 для DELETE
        assert response.status_code == 200
        # Тело ответа обычно пустое или пустой JSON
        assert not response.content or response.json() == {}
