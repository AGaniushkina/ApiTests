import pytest
import allure
from requests import Session
import logging

from config.config import Config

logger = logging.getLogger(__name__)

@allure.suite("Тестирование API (Users)")
class TestJsonPlaceholderUsers:

    @pytest.fixture(autouse=True)
    def setup(self):
        self.session = Session()
        self.base_url = Config.BASE_URL

    @allure.title("GET: Получение списка всех пользователей")
    def test_get_users(self):
        response = self.session.get(f"{self.base_url}/users")
        assert response.status_code == 200
        assert isinstance(response.json(), list)
        assert len(response.json()) > 0  # проверяем, что список не пустой

    @allure.title("GET: Получение пользователя с ID {user_id}")
    @pytest.mark.parametrize("user_id", [1, 2, 3])
    def test_get_user_by_id(self, user_id):
        response = self.session.get(f"{self.base_url}/users/{user_id}")
        assert response.status_code == 200

        user_data = response.json()
        assert user_data["id"] == user_id
        assert "name" in user_data
        assert "email" in user_data

    @allure.title("POST: Создание нового пользователя")
    def test_create_user(self):
        # сайт не сохраняет созданные ресурсы — возвращает переданный объект с ID
        payload = {
            "name": "Leanne Graham",
            "username": "Bret",
            "email": "sincere@april.com"
        }
        response = self.session.post(f"{self.base_url}/users", json=payload)
        logger.info(response.json())

        assert response.status_code == 201  # сайт возвращает 201
        response_data = response.json()

        for key, value in payload.items():
            assert response_data[key] == value

        assert "id" in response_data

    @allure.title("PUT: Полное обновление пользователя с ID {user_id}")
    @pytest.mark.parametrize("user_id", [1])
    def test_update_user(self, user_id):
        payload = {
            "id": user_id,
            "name": "Updated Name",
            "username": "updated_user",
            "email": "updated@example.com"
        }
        response = self.session.put(f"{self.base_url}/users/{user_id}", json=payload)
        logger.info(response.json())

        assert response.status_code == 200
        response_data = response.json()

        for key, value in payload.items():
            assert response_data[key] == value

    @allure.title("DELETE: Удаление пользователя с ID {user_id} (фиктивное удаление)")
    @pytest.mark.parametrize("user_id", [1])
    def test_delete_user(self, user_id):
        response = self.session.delete(f"{self.base_url}/users/{user_id}")
        # сайт всегда возвращает 200 для DELETE и пустой JSON-объект {}
        assert response.status_code == 200
        assert response.json() == {}

    @allure.title("GET: Получить посты пользователя с ID {user_id}")
    @pytest.mark.parametrize("user_id", [1, 2])
    def test_get_user_posts(self, user_id):
        response = self.session.get(f"{self.base_url}/posts?userId={user_id}")
        assert response.status_code == 200
        posts = response.json()

        assert isinstance(posts, list)
        if posts:
            for post in posts:
                assert post["userId"] == user_id
                assert "title" in post
                assert "body" in post

    @allure.title("GET: Получение задач пользователя с ID {user_id}")
    @pytest.mark.parametrize("user_id", [1, 2])
    def test_get_user_todos(self, user_id):
        response = self.session.get(f"{self.base_url}/todos?userId={user_id}")
        assert response.status_code == 200
        todos = response.json()

        assert isinstance(todos, list)
        if todos:
            for todo in todos:
                assert todo["userId"] == user_id
                assert "title" in todo
                assert "completed" in todo

