from typing import Optional

class NotificationService:
    def __init__(self):
        self.sender_id = "system"
        self.status = "active"
    
    def send_email(self, to: str, subject: str, body: str) -> bool:
        # send email notification
        print(f"EMAIL SENT:")
        print(f"   To: {to}")
        print(f"   Subject: {subject}")
        print(f"   Body: {body}")
        return True
    
    def send_sms(self, to: str, message: str) -> bool:
        # send sms notification
        print(f"SMS SENT:")
        print(f"   To: {to}")
        print(f"   Message: {message}")
        return True
    
    def send_2fa_code(self, to: str, code: str, method: str = "email") -> bool:
        # send 2fa code
        if method == "email":
            return self.send_email(to, "2FA Code", f"Your 2FA code is: {code}")
        elif method == "sms":
            return self.send_sms(to, f"Your 2FA code is: {code}")
        return False
    
    def log_notification(self, notification_type: str, recipient: str, status: str) -> bool:
        # log notification
        print(f"NOTIFICATION LOGGED: {notification_type} to {recipient} - {status}")
        return True
