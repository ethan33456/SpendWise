from typing import List, Optional

class User:
    def __init__(self, user_id: int, name: str, email: str, phone: str, password: str):
        self.user_id = user_id
        self.name = name
        self.email = email
        self.phone = phone
        self._password = password 
        self.budgets: List['Budget'] = []
        self.is_logged_in = False
    
    def login(self, email: str, password: str) -> bool:
        # login user with email and password
        if self.email == email and self._password == password:
            self.is_logged_in = True
            return True
        return False
    
    def logout(self):
        # logout user
        self.is_logged_in = False
    
    def select_budget(self, budget_id: int) -> Optional['Budget']:
        # select a budget by id
        for budget in self.budgets:
            if budget.budget_id == budget_id:
                return budget
        return None
    
    def request_export(self, budget_id: int) -> bool:
        # request budget export
        budget = self.select_budget(budget_id)
        if budget and budget.is_complete:
            return True
        return False
    
    def view_budget(self, budget_id: int) -> Optional['Budget']:
        # view budget details
        return self.select_budget(budget_id)
    
    def add_budget(self, budget: 'Budget'):
        # add budget to user
        self.budgets.append(budget)
    
    def __str__(self):
        return f"User(id={self.user_id}, name='{self.name}', email='{self.email}')"
