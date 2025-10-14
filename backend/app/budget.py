from typing import Dict, Any

class Budget:
    def __init__(self, budget_id: int, title: str, total_amount: float, user_id: int):
        self.budget_id = budget_id
        self.title = title
        self.ai_generated = False
        self.total_amount = total_amount
        self.is_complete = False
        self.user_id = user_id
        self.categories: Dict[str, float] = {}
    
    def calculate_totals(self) -> float:
        # calculate total budget amount
        return sum(self.categories.values())
    
    def validate_budget(self) -> bool:
        # validate if budget is complete
        if not self.categories:
            return False
        calculated_total = self.calculate_totals()
        return abs(calculated_total - self.total_amount) < 0.01  # allow small rounding errors
    
    def get_budget_data(self) -> Dict[str, Any]:
        # get budget data for export
        return {
            "budget_id": self.budget_id,
            "title": self.title,
            "total_amount": self.total_amount,
            "categories": self.categories,
            "is_complete": self.is_complete,
            "ai_generated": self.ai_generated
        }
    
    def mark_complete(self):
        # mark budget as complete
        if self.validate_budget():
            self.is_complete = True
    
    def add_category(self, category: str, amount: float):
        # add budget category
        self.categories[category] = amount
    
    def __str__(self):
        return f"Budget(id={self.budget_id}, title='{self.title}', amount={self.total_amount})"
