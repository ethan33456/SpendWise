from typing import List, Optional

class Database:
    def __init__(self):
        self.user_table = "users"
        self.session_table = "sessions"
        self.log_table = "logs"
        self.is_connected = True
        self.users: List[dict] = [] 
        self.sessions: List[dict] = []
        self.logs: List[dict] = []
    
    def save_user(self, user_data: dict) -> bool:
        # save user to database
        if self.is_connected:
            self.users.append(user_data)
            return True
        return False
    
    def find_user_by_email(self, email: str) -> Optional[dict]:
        # find user by email
        for user in self.users:
            if user.get("email") == email:
                return user
        return None
    
    def update_session(self, session_data: dict) -> bool:
        # update session in database
        if self.is_connected:
            self.sessions.append(session_data)
            return True
        return False
    
    def delete_session(self, session_id: str) -> bool:
        # delete session from database
        self.sessions = [s for s in self.sessions if s.get("id") != session_id]
        return True
    
    def log_event(self, event: str, details: dict) -> bool:
        # log event to database
        if self.is_connected:
            log_entry = {
                "event": event,
                "details": details,
                "timestamp": "2024-01-01 12:00:00" 
            }
            self.logs.append(log_entry)
            return True
        return False