import unittest
from user import User
from user_service import UserService
from user_util import UserUtil
from datetime import datetime

class TestUser(unittest.TestCase):
    def test_get_details(self):
        user = User(1, "John", "Doe", "1990-01-01")
        user.email = "john.doe@example.com"
        self.assertEqual(user.get_details(), "User ID: 1, Name: John Doe, Email: john.doe@example.com, Birthday: 1990-01-01")

    def test_get_age(self):
        user = User(1, "John", "Doe", "1990-01-01")
        self.assertEqual(user.get_age(), datetime.today().year - 1990)

class TestUserService(unittest.TestCase):
    def test_add_user(self):
        user = User(1, "John", "Doe", "1990-01-01")
        UserService.add_user(user)
        self.assertEqual(UserService.get_number(), 1)

    def test_find_user(self):
        user = User(1, "John", "Doe", "1990-01-01")
        UserService.add_user(user)
        found_user = UserService.find_user(1)
        self.assertEqual(found_user.name, "John")

    def test_delete_user(self):
        user = User(1, "John", "Doe", "1990-01-01")
        UserService.add_user(user)
        UserService.delete_user(1)
        self.assertEqual(UserService.get_number(), 0)

class TestUserUtil(unittest.TestCase):
    def test_generate_user_id(self):
        user_id = UserUtil.generate_user_id()
        self.assertTrue(user_id.startswith(str(datetime.today().year)[2:]))  # Проверка, что начинается с двух последних цифр года

    def test_generate_password(self):
        password = UserUtil.generate_password()
        self.assertTrue(UserUtil.is_strong_password(password))

    def test_generate_email(self):
        email = UserUtil.generate_email("John", "Doe", "example.com")
        self.assertEqual(email, "john.doe@example.com")

    def test_validate_email(self):
        self.assertTrue(UserUtil.validate_email("john.doe@example.com"))
        self.assertFalse(UserUtil.validate_email("john.doe@com"))
