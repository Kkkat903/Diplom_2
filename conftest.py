import pytest
import requests
import generators
from data import Url as u
from data import Flags as f
import allure


@pytest.fixture
@allure.title("Генерация данных пользователя")
@allure.description("Создаёт уникальные тестовые данные пользователя: логин, пароль и имя")
def generate_user_data():
    return generators.generate_user_data()

@allure.title("Регистрация пользователя")
@allure.description("Регистрирует пользователя с уникальными данными")
@pytest.fixture
def register_user(generate_user_data):
    response = requests.post(f"{u.BASE_URL}{u.REGISTRATION_URL}", json=generate_user_data)
    return generate_user_data

@allure.title("Получение accessТoken")
@allure.description("Регистрирует пользователя и получает accessТoken")
@pytest.fixture
def get_accesstoken(generate_user_data):
    response = requests.post(f"{u.BASE_URL}{u.REGISTRATION_URL}", json=generate_user_data)
    accesstoken = response.json()[f.ACCESS_TOKEN]
    
    yield accesstoken
    
    requests.delete(
            f'{u.BASE_URL}{u.DELETE_USER}', headers={'Authorization': f'Bearer {accesstoken}'}
        )

@allure.title("Получение хэшей ингредиентов")
@pytest.fixture
def get_ingredients():
    response = requests.get(f'{u.BASE_URL}{u.GET_INGREDIENTS}')

    ingredients = response.json()["data"]
    ingredient_ids = []

    for ingredient in ingredients[:2]:
        ingredient_ids.append(ingredient["_id"])

    return ingredient_ids