from faker import Faker
import uuid

faker = Faker()

def generate_payload():
    """Создаёт уникальные данные для регистрации пользователя."""
    return {
        "email": f"{faker.user_name()}_{uuid.uuid4().hex[:6]}@example.com",
        "password": faker.password(),
        "name": faker.first_name()
    }
