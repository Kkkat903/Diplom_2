import requests
from data import Url as u
from data import ResponseMessage as r
import allure
from data import Flags as f


class TestOrder:

    @allure.title("Создание заказа зарегестрированным пользователем")
    @allure.description("Проверяет оформление заказа залогиненым пользователем. Проверяет в ответе статус 200 и наличие номера заказа.")
    def test_order_with_login_success(self, get_accesstoken, get_ingredients):

        with allure.step("Подготовить данные для авторизации и заказа"):
            order_data = {"ingredients": get_ingredients}
            headers = {"Authorization": get_accesstoken}

        with allure.step("Отправить запрос на создание заказа"):
            response = requests.post(f'{u.BASE_URL}{u.CREATE_ORDER}', headers=headers, json=order_data)

        with allure.step("Проверить успешный статус ответа 200"):
            assert response.status_code == 200
        with allure.step("Проверить True в ответе"):
            assert response.json()["success"] is True
        with allure.step("Проверить наличие номера заказа в ответе"):
            assert f.ACCESS_ORDER in response.json()["order"]


    @allure.title("Создание заказа незарегестрированным пользователем")
    @allure.description("Проверяет оформление заказа незалогиненым пользователем. Проверяет в ответе статус 200 и наличие номера заказа.")
    def test_order_without_login_success(self, get_ingredients):

        with allure.step("Подготовить данные для заказа"):
            order_data = {"ingredients": get_ingredients}
        
        with allure.step("Отправить запрос на создание заказа"):
            response = requests.post(f'{u.BASE_URL}{u.CREATE_ORDER}', json=order_data)

        with allure.step("Проверить успешный статус ответа 200"):
            assert response.status_code == 200
        with allure.step("Проверить True в ответе"):
            assert response.json()["success"] is True
        with allure.step("Проверить наличие номера заказа в ответе"):
            assert f.ACCESS_ORDER in response.json()["order"]

    @allure.title("Создание заказа без ингредиентов")
    @allure.description("Проверяет оформление заказа без ингредиентов залогиненым пользователем. Проверяет в ответе статус 400 и сообщение об ошибке")
    def test_order_without_ingredients(self, get_accesstoken):

        with allure.step("Подготовить данные для авторизации"):
            headers = {"Authorization": get_accesstoken}

        with allure.step("Отправить запрос на создание заказа без ингредиентов"): 
            response = requests.post(f'{u.BASE_URL}{u.CREATE_ORDER}', headers=headers)

        with allure.step("Проверить статус ответа 400"):
            assert response.status_code == 400
        with allure.step("Проверить False в ответе"):
            assert response.json()["success"] is False
        with allure.step("Проверить сообщение об ошибке"):
            assert response.json()["message"] == r.ORDER_WITHOUT_INGREDIENT

    @allure.title("Создание заказа с неверным хэшем ингредиентов")
    @allure.description("Проверяет оформление заказа с невалидным хэшем ингредиентов залогиненым пользователем. Проверяет в ответе статус 500")
    def test_order_with_invalid_ingredients_id(self, get_ingredients, get_accesstoken):
        
        with allure.step("Подготовить данные для заказа"):    
            wrong_id = {"ingredients": get_ingredients + ["wrong"]}
            headers = {"Authorization": get_accesstoken}
        
        with allure.step("Отправить запрос на создание заказа с невалидным хэшем ингредиента"): 
            response = requests.post(f'{u.BASE_URL}{u.CREATE_ORDER}', headers=headers, json=wrong_id)

        with allure.step("Проверить статус ответа 500"):
            assert response.status_code == 500

