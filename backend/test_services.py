import unittest
from app.budget_export_service import BudgetExportService
from app.notification_manager import NotificationManager
from app.database import Database

class TestServices(unittest.TestCase):
    
    def test_export_service(self):
        # test export service
        service = BudgetExportService()
        self.assertEqual(service.export_format, "PDF")
    
    def test_notification_manager(self):
        # test notification manager
        manager = NotificationManager()
        manager.show_success_message("Test")
        self.assertEqual(manager.type, "success")
    
    def test_database(self):
        # test database
        db = Database()
        user_data = {"name": "John", "email": "john@test.com"}
        result = db.save_user(user_data)
        self.assertTrue(result)

if __name__ == '__main__':
    unittest.main()
