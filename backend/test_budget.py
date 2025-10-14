import unittest
from app.budget import Budget

class TestBudget(unittest.TestCase):
    
    def test_create_budget(self):
        # test budget creation
        budget = Budget(1, "Monthly Budget", 1000.0, 1)
        self.assertEqual(budget.title, "Monthly Budget")
        self.assertEqual(budget.total_amount, 1000.0)
    
    def test_add_category(self):
        # test adding categories
        budget = Budget(1, "Test Budget", 1000.0, 1)
        budget.add_category("Food", 500.0)
        budget.add_category("Rent", 500.0)
        self.assertEqual(len(budget.categories), 2)
    
    def test_validate_budget(self):
        # test budget validation
        budget = Budget(1, "Test Budget", 1000.0, 1)
        budget.add_category("Food", 500.0)
        budget.add_category("Rent", 500.0)
        self.assertTrue(budget.validate_budget())

if __name__ == '__main__':
    unittest.main()
