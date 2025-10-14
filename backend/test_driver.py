from app.user import User
from app.budget import Budget
from app.budget_export_service import BudgetExportService
from app.pdf_generator import PDFGenerator
from app.notification_manager import NotificationManager
from app.auth_controller import AuthController
from app.two_factor_auth_service import TwoFactorAuthService
from app.database import Database
from app.notification_service import NotificationService

def test_user_operations():
    #test user class functionality
    print("=== Testing User Operations ===")
    
    # create user
    user = User(1, "John Doe", "john@example.com", "1234567890", "password123")
    print(f"1. Created user: {user}")
    
    # test login
    print("2. Testing login...")
    if user.login("john@example.com", "password123"):
        print("   Login successful")
    else:
        print("   Login failed")
    
    # test wrong password
    if not user.login("john@example.com", "wrongpassword"):
        print("   Wrong password correctly rejected")
    
    # test logout
    user.logout()
    print("3. User logged out")

def test_budget_operations():
    #test budget class functionality
    print("\n=== Testing Budget Operations ===")
    
    # create budget
    budget = Budget(1, "Monthly Budget", 2500.0, 1)
    print(f"1. Created budget: {budget}")
    
    # add categories
    budget.add_category("Food", 800.0)
    budget.add_category("Rent", 1200.0)
    budget.add_category("Transportation", 300.0)
    budget.add_category("Entertainment", 200.0)
    print("2. Added budget categories")
    
    # test calculations
    total = budget.calculate_totals()
    print(f"3. Calculated total: ${total}")
    
    # test validation
    if budget.validate_budget():
        print("4. Budget validation passed")
        budget.mark_complete()
        print("5. Budget marked as complete")
    else:
        print("4. Budget validation failed")
    
    # test get data
    data = budget.get_budget_data()
    print(f"6. Budget data: {data}")

def test_export_workflow():
    #test budget export workflow
    print("\n=== Testing Budget Export Workflow ===")
    
    # create user and budget
    user = User(1, "John Doe", "john@example.com", "1234567890", "password123")
    budget = Budget(1, "Monthly Budget", 2500.0, 1)
    budget.add_category("Food", 800.0)
    budget.add_category("Rent", 1200.0)
    budget.add_category("Transportation", 300.0)
    budget.add_category("Entertainment", 200.0)
    budget.mark_complete()
    
    user.add_budget(budget)
    user.login("john@example.com", "password123")
    
    # test export request
    print("1. User requests budget export...")
    if user.request_export(1):
        print("   Export request successful")
        
        # create export service
        export_service = BudgetExportService()
        print("2. Created export service")
        
        # generate pdf
        if export_service.generate_pdf(budget):
            print("3. PDF generated successfully")
            file_path = export_service.trigger_download()
            print(f"4. File ready for download: {file_path}")
        else:
            print("3. PDF generation failed")
    else:
        print("   Export request failed")

def test_notification_system():
    #test notification system
    print("\n=== Testing Notification System ===")
    
    # create notification manager
    notifier = NotificationManager()
    print("1. Created notification manager")
    
    # test success message
    notifier.show_success_message("Budget exported successfully!")
    
    # test error message
    notifier.show_error_message("Failed to export budget")
    
    # test notification service
    notification_service = NotificationService()
    print("2. Created notification service")
    
    # test email
    notification_service.send_email("user@example.com", "Test Subject", "Test message")
    
    # test 2fa code
    notification_service.send_2fa_code("user@example.com", "123456", "email")

def test_authentication_flow():
    """test authentication flow"""
    print("\n=== Testing Authentication Flow ===")
    
    # create auth controller
    auth_controller = AuthController()
    print("1. Created auth controller")
    
    # create user
    user = User(1, "John Doe", "john@example.com", "1234567890", "password123")
    
    # test login form
    form = auth_controller.show_login_form()
    print(f"2. Login form: {form}")
    
    # test login process
    if auth_controller.process_login("john@example.com", "password123", user):
        print("3. Login process successful")
    else:
        print("3. Login process failed")
    
    # test 2fa
    two_factor = TwoFactorAuthService()
    print("4. Created 2FA service")
    
    # send 2fa code
    if two_factor.send_code("john@example.com", "email"):
        print("5. 2FA code sent")
        
        # validate code (using the generated code)
        if two_factor.validate_code(two_factor.code):
            print("6. 2FA code validated")
        else:
            print("6. 2FA code validation failed")

def test_database_operations():
    """test database operations"""
    print("\n=== Testing Database Operations ===")
    
    # create database
    db = Database()
    print("1. Created database connection")
    
    # save user
    user_data = {"user_id": 1, "name": "John Doe", "email": "john@example.com"}
    if db.save_user(user_data):
        print("2. User saved to database")
    
    # find user
    found_user = db.find_user_by_email("john@example.com")
    if found_user:
        print(f"3. User found: {found_user}")
    
    # update session
    session_data = {"id": "session_123", "user_id": 1}
    if db.update_session(session_data):
        print("4. Session updated")
    
    # log event
    if db.log_event("user_login", {"user_id": 1}):
        print("5. Event logged")

def main():
    #main test driver function
    print("SpendWise Test Driver Application")
    print("=" * 50)
    
    # run all tests
    test_user_operations()
    test_budget_operations()
    test_export_workflow()
    test_notification_system()
    test_authentication_flow()
    test_database_operations()
    
    print("\n" + "=" * 50)
    print("All tests completed!")
    print("\nClasses tested:")
    print("- User")
    print("- Budget")
    print("- BudgetExportService")
    print("- PDFGenerator")
    print("- NotificationManager")
    print("- AuthController")
    print("- TwoFactorAuthService")
    print("- Database")
    print("- NotificationService")

if __name__ == "__main__":
    main()
