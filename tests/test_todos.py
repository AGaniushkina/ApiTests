import pytest
import allure
from requests import Session
import logging
import random

from config.config import Config

logger = logging.getLogger(__name__)

@allure.suite("Тестирование Задач (Todos) — JSONPlaceholder")
class TestJsonPlaceholderTodos:

    @pytest.fixture(autouse=True)
    def setup(self):
        self.session = Session()
        self.base_url = Config.BASE_URL

    @allure.title("GET: Получение списка всех todos")
    def test_get_all_todos(self):
        response = self.session.get(f"{self.base_url}/todos")
        assert response.status_code == 200
        todos = response.json()
        assert isinstance(todos, list)
        assert len(todos) > 0  # проверяем, что список не пустой

    @allure.title("GET: Получение задач с фильтрацией по userId и статусу completed")
    @pytest.mark.parametrize("user_id,completed", [(1, True), (2, False)])
    def test_get_todos_with_filters(self, user_id, completed):
        params = {
            "userId": user_id,
            "completed": str(completed).lower()
        }
        response = self.session.get(f"{self.base_url}/todos", params=params)
        assert response.status_code == 200
        filtered_todos = response.json()

        assert isinstance(filtered_todos, list)
        if filtered_todos:  # если есть задачи
            for todo in filtered_todos:
                assert todo["userId"] == user_id
                assert todo["completed"] is completed
                assert "title" in todo

    @allure.title("GET: Получение задачи по ID")
    @pytest.mark.parametrize("todo_id", [1, 22])
    def test_get_todo_by_id(self, todo_id):
        response = self.session.get(f"{self.base_url}/todos/{todo_id}")
        assert response.status_code == 200

        todo_data = response.json()
        assert todo_data["id"] == todo_id
        assert "title" in todo_data
        assert "completed" in todo_data
        assert "userId" in todo_data

    @allure.title("POST: Создание новой задачи")
    def test_create_todo(self):
        unique_title = f"Task {random.randint(1000, 9999)}"
        payload = {
            "title": unique_title,
            "completed": False,
            "userId": 1
        }
        response = self.session.post(f"{self.base_url}/todos", json=payload)
        logger.info(response.json())

        assert response.status_code == 201  # JSONPlaceholder возвращает 201 для POST
        created_todo = response.json()

        # Проверяем, что возвращённые данные соответствуют отправленным
        for key, value in payload.items():
            assert created_todo[key] == value

        # В ответе должен быть ID (но он не сохраняется на сервере)
        assert "id" in created_todo

    @allure.title("PUT: Полное обновление задачи")
    @pytest.mark.parametrize("todo_id", [1, 23])
    def test_update_todo(self, todo_id):
        payload = {
            "id": todo_id,
            "title": "Updated Title",
            "completed": True,
            "userId": 1
        }
        response = self.session.put(f"{self.base_url}/todos/{todo_id}", json=payload)
        logger.info(response.json())

        assert response.status_code == 200
        updated_todo = response.json()

        # JSONPlaceholder просто возвращает переданный объект
        for key, value in payload.items():
            assert updated_todo[key] == value

    @allure.title("DELETE: Удаление задачи")
    @pytest.mark.parametrize("todo_id", [1, 32])
    def test_delete_todo(self, todo_id):
        response = self.session.delete(f"{self.base_url}/todos/{todo_id}")
        # JSONPlaceholder всегда возвращает 200 для DELETE
        assert response.status_code == 200
        # Тело ответа обычно пустое или пустой JSON
        assert not response.content or response.json() == {}
