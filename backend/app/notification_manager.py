from datetime import datetime
from typing import Optional

class NotificationManager:
    def __init__(self):
        self.message = ""
        self.type = ""
        self.timestamp: Optional[datetime] = None
    
    def show_success_message(self, message: str):
        # show success notification
        self.message = message
        self.type = "success"
        self.timestamp = datetime.now()
        print(f"SUCCESS: {message}")
    
    def show_error_message(self, message: str):
        # show error notification
        self.message = message
        self.type = "error"
        self.timestamp = datetime.now()
        print(f"ERROR: {message}")
    
    def get_notification(self) -> dict:
        # get notification details
        return {
            "message": self.message,
            "type": self.type,
            "timestamp": self.timestamp
        }
