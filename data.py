
class Url:
    BASE_URL = 'https://stellarburgers.education-services.ru/'
    REGISTRATION_URL = 'api/auth/register'
    LOGIN_URL = 'api/auth/login'
    CREATE_ORDER = 'api/orders'
    DELETE_USER = 'api/auth/user'
    GET_INGREDIENTS = "api/ingredients"

class ResponseMessage:
    ERROR_DUPLICATE_USER = "User already exists"
    MISSING_REQUIRED_FIELDS = "Email, password and name are required fields"
    USER_LOGIN_SUCCESS = True
    ERROR_USER_NOT_FOUND = "email or password are incorrect"
    GET_INGREDIENTS_SUCCESS = True
    ORDER_WITHOUT_INGREDIENT = "Ingredient ids must be provided"

class Flags:
    ACCESS_TOKEN = "accessToken"
    ACCESS_ORDER = "number"
