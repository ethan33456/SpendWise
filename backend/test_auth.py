import unittest
from app.auth_controller import AuthController
from app.two_factor_auth_service import TwoFactorAuthService

class TestAuth(unittest.TestCase):
    
    def test_auth_controller(self):
        # test auth controller
        auth = AuthController()
        self.assertEqual(auth.auth_status, "logged_out")
    
    def test_2fa_service(self):
        # test 2fa service
        twofa = TwoFactorAuthService()
        code = twofa.generate_code()
        self.assertEqual(len(code), 6)

if __name__ == '__main__':
    unittest.main()
