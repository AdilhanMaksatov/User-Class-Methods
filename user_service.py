class UserService:
    users = {}

    @classmethod
    def add_user(cls, user):
        """Добавляет пользователя в систему."""
        cls.users[user.user_id] = user

    @classmethod
    def find_user(cls, user_id):
        """Находит пользователя по его ID."""
        return cls.users.get(user_id, None)

    @classmethod
    def delete_user(cls, user_id):
        """Удаляет пользователя по его ID."""
        if user_id in cls.users:
            del cls.users[user_id]

    @classmethod
    def update_user(cls, user_id, user_update):
        """Обновляет данные пользователя."""
        user = cls.find_user(user_id)
        if user:
            user.name = user_update.name
            user.surname = user_update.surname
            user.birthday = user_update.birthday
            user.email = user_update.email
            user.password = user_update.password

    @classmethod
    def get_number(cls):
        """Возвращает количество пользователей в системе."""
        return len(cls.users)
