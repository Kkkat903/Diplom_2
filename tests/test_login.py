import requests
from data import Url as u
from data import ResponseMessage as r
import pytest
import allure


class TestLogin:
    @allure.title("Успешная авторизация пользователя")
    @allure.description("Проверяет, что зарегистрированный пользователь может авторизоваться с корректными логином и паролем.")
    def test_login_success(self, register_user):

        with allure.step("Подготовить данные для авторизации"):
            login_data = {
            "email": register_user["email"],
            "password": register_user["password"]
        }

        with allure.step("Отправить запрос на авторизацию пользователя"):
            response = requests.post(f'{u.BASE_URL}{u.LOGIN_URL}', json=login_data)
        
        with allure.step("Проверить успешный статус ответа 200"):
            assert response.status_code == 200
        with allure.step("Проверить наличие True в ответе"):
            assert response.json()["success"] == r.USER_LOGIN_SUCCESS


    @allure.title("Авторизация с некорректными данными")
    @allure.description("Проверяет, что API возвращает ошибку 401, если логин или пароль зарегистрированного пользователя указаны неверно.")
    @pytest.mark.parametrize("wrong_field", ["email", "password"])
    def test_login_with_wrong_field(self, generate_user_data, wrong_field):
        
        with allure.step("Создать нового пользователя"):
            response = requests.post(f"{u.BASE_URL}{u.REGISTRATION_URL}", json=generate_user_data)
        
        with allure.step("Подготовить данные с некорректным значением"):
            login_data = {
                'email': generate_user_data['email'],
                'password': generate_user_data['password']
            }
        login_data[wrong_field] = login_data[wrong_field] + 'wrong'

        with allure.step("Отправить запрос на авторизацию"):
            response = requests.post(f'{u.BASE_URL}{u.LOGIN_URL}', json=login_data)
        
        with allure.step("Проверить код ответа 401"):
            assert response.status_code == 401
        with allure.step("Проверить сообщение о неккоректных данных"):
            assert response.json()['message'] == r.ERROR_USER_NOT_FOUND