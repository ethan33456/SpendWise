from datetime import datetime, timedelta
from typing import Optional

class TwoFactorAuthService:
    def __init__(self):
        self.code = ""
        self.expiry_time: Optional[datetime] = None
        self.delivery_method = "email"
        self.contact_info = ""
        self.is_verified = False
    
    def generate_code(self) -> str:
        # generate 6 digit code
        import random
        self.code = str(random.randint(100000, 999999))
        self.expiry_time = datetime.now() + timedelta(minutes=5)
        return self.code
    
    def send_code(self, contact: str, method: str = "email") -> bool:
        # send code via email or sms
        self.contact_info = contact
        self.delivery_method = method
        code = self.generate_code()
        print(f"2FA code sent to {contact} via {method}: {code}")
        return True
    
    def validate_code(self, input_code: str) -> bool:
        # validate the code
        if not self.code or not self.expiry_time:
            return False
        
        if datetime.now() > self.expiry_time:
            print("Code expired")
            return False
        
        if input_code == self.code:
            self.is_verified = True
            return True
        
        return False
    
    def resend_code(self) -> bool:
        # resend the code
        if self.contact_info:
            return self.send_code(self.contact_info, self.delivery_method)
        return False
