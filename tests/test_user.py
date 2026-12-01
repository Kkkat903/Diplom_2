import requests
from data import Url as u
from data import Flags as f
from data import ResponseMessage as r
import allure
import pytest



class TestCreateUser:

    @allure.title("Успешное создание пользователя")
    @allure.description("Проверяет, что аккаунт пользователя успешно создаётся с корректными данными.Ожидаемый статус ответа — 201, в теле ответа ключ accessToken.")
    def test_create_user_success(self, generate_user_data):
        
        with allure.step("Отправить POST-запрос на создание пользователя"):
            response = requests.post(f'{u.BASE_URL}{u.REGISTRATION_URL}', json=generate_user_data)

        with allure.step("Проверить код ответа 200"):
            assert response.status_code == 200
        with allure.step("Проверить тело ответа об успешном создании"):
            assert f.ACCESS_TOKEN in response.json()

    @allure.title("Создание пользователя с уже существующим логином")
    @allure.description("Проверяет, что API не позволяет создать двух пользователей с одинаковым логином и возвращает ошибку 403.")
    def test_create_user_duplicate_login_shows_error(self, generate_user_data):

        with allure.step("Создать первого пользователя"):
            response = requests.post(f'{u.BASE_URL}{u.REGISTRATION_URL}', json=generate_user_data)
        
        with allure.step("Повторно отправить запрос с теми же данными"):
            response = requests.post(f'{u.BASE_URL}{u.REGISTRATION_URL}', json=generate_user_data)
        
        with allure.step("Проверить статус ошибки 403 при повторном создании"):
            assert response.status_code == 403
        with allure.step("Проверить сообщение об уже существующем логине"):
            assert response.json()["message"] == r.ERROR_DUPLICATE_USER

    @allure.title("Создание пользователя без обязательного поля")
    @allure.description("Проверяет, что API возвращает ошибку 403, если при создании пользователя не передано одно из обязательных полей.")
    @pytest.mark.parametrize("required_field", ["email","password", "name"])
    def test_create_user_without_required_fields(self, generate_user_data, required_field):
        
        with allure.step("Удалить обязательное поле из данных пользователя"):
            del generate_user_data[required_field]
        
        with allure.step("Отправить POST-запрос на создание пользователя"):
            response = requests.post(f'{u.BASE_URL}{u.REGISTRATION_URL}', json=generate_user_data)
        
        with allure.step("Проверить статус ответа 403"):
            assert response.status_code == 403
        with allure.step("Проверить сообщение об отсутствии обязательных данных"):
            assert response.json()["message"] == r.MISSING_REQUIRED_FIELDS
