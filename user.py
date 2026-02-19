from datetime import datetime

class User:
    def __init__(self, user_id, name, surname, birthday):
        """Инициализирует пользователя с его данными."""
        self.user_id = user_id
        self.name = name
        self.surname = surname
        self.email = None
        self.password = None
        self.birthday = datetime.strptime(birthday, "%Y-%m-%d")

    def get_details(self):
        """Возвращает строку с деталями пользователя."""
        return f"User ID: {self.user_id}, Name: {self.name} {self.surname}, Email: {self.email}, Birthday: {self.birthday.strftime('%Y-%m-%d')}"

    def get_age(self):
        """Вычисляет и возвращает возраст пользователя."""
        today = datetime.today()
        age = today.year - self.birthday.year
        if today.month < self.birthday.month or (today.month == self.birthday.month and today.day < self.birthday.day):
            age -= 1
        return age
