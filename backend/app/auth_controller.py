from datetime import datetime
from typing import Optional

class AuthController:
    def __init__(self):
        self.current_session = ""
        self.login_attempts = 0
        self.session_expiry: Optional[datetime] = None
        self.auth_status = "logged_out"
        self.error_message = ""
    
    def show_login_form(self) -> dict:
        # show login form 
        return {
            "form_type": "login",
            "fields": ["email", "password"]
        }
    
    def process_login(self, email: str, password: str, user) -> bool:
        # process user login
        if user.login(email, password):
            self.current_session = f"session_{user.user_id}"
            self.auth_status = "logged_in"
            self.login_attempts = 0
            return True
        else:
            self.login_attempts += 1
            self.error_message = "Invalid credentials"
            return False
    
    def process_registration(self, user_data: dict) -> bool:
        # process user registration 
        self.auth_status = "registered"
        return True
    
    def send_2fa_code(self, email: str) -> bool:
        # send 2fa code 
        print(f"2FA code sent to {email}: 123456")
        return True
    
    def validate_2fa(self, code: str) -> bool:
        # validate 2fa code 
        return code == "123456"
