import unittest
from app.user import User

class TestUser(unittest.TestCase):
    
    def test_create_user(self):
        # test user creation
        user = User(1, "John Doe", "john@test.com", "1234567890", "password123")
        self.assertEqual(user.name, "John Doe")
        self.assertEqual(user.email, "john@test.com")
    
    def test_login(self):
        # test login
        user = User(1, "John", "john@test.com", "123", "pass123")
        result = user.login("john@test.com", "pass123")
        self.assertTrue(result)
    
    def test_logout(self):
        # test logout
        user = User(1, "John", "john@test.com", "123", "pass123")
        user.login("john@test.com", "pass123")
        user.logout()
        self.assertFalse(user.is_logged_in)

if __name__ == '__main__':
    unittest.main()
