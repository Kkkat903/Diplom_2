from faker import Faker


fake = Faker()

def email_generator():
    generated_email = fake.email()
    return generated_email

def passsword_generator():
    generated_password = fake.password()
    return generated_password

def name_generator():
    generated_name = fake.name()
    return generated_name
