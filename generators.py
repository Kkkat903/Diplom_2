from faker import Faker


fake = Faker()

def email_generator():
    generated_email = fake.email()
    return generated_email

def password_generator():
    generated_password = fake.password()
    return generated_password

def name_generator():
    generated_name = fake.name()
    return generated_name

def generate_user_data():
    user_data = {
        "email": email_generator(),
        "password": password_generator(),
        "name": name_generator()
    }
    return user_data
