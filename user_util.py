import random
import string
import re
from datetime import datetime

class UserUtil:
    @staticmethod
    def generate_user_id():
        """Генерирует уникальный user_id."""
        year = datetime.today().year
        year_prefix = str(year)[2:]  # Берем последние 2 цифры года
        random_digits = ''.join(random.choices(string.digits, k=7))  # Генерируем 7 случайных цифр
        return year_prefix + random_digits

    @staticmethod
    def generate_password():
        """Генерирует надежный пароль."""
        while True:
            password = ''.join(random.choices(string.ascii_letters + string.digits + string.punctuation, k=12))
            if UserUtil.is_strong_password(password):
                return password

    @staticmethod
    def is_strong_password(password):
        """Проверяет, является ли пароль надежным."""
        if len(password) >= 8 and any(c.isupper() for c in password) and any(c.islower() for c in password) and any(c.isdigit() for c in password) and any(c in string.punctuation for c in password):
            return True
        return False

    @staticmethod
    def generate_email(name, surname, domain):
        """Генерирует email на основе имени и фамилии пользователя."""
        return f"{name.lower()}.{surname.lower()}@{domain}"

    @staticmethod
    def validate_email(email):
        """Проверяет корректность email-адреса с помощью регулярного выражения."""
        pattern = r"^[a-z0-9]+(?:\.[a-z0-9]+)*@[a-z0-9-]+\.[a-z0-9-]+$"
        return bool(re.match(pattern, email))
