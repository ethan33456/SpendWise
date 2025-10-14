import unittest
import sys
import os

# add the current directory to the path so we can import our modules
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# import all test modules
from test_user import TestUser
from test_budget import TestBudget
from test_auth import TestAuth
from test_services import TestServices

def run_all_tests():
    #run all unit tests
    print("Running SpendWise Unit Tests")
    print("=" * 40)
    
    # create test suite
    test_suite = unittest.TestSuite()
    
    # add all test classes
    loader = unittest.TestLoader()
    test_suite.addTest(loader.loadTestsFromTestCase(TestUser))
    test_suite.addTest(loader.loadTestsFromTestCase(TestBudget))
    test_suite.addTest(loader.loadTestsFromTestCase(TestAuth))
    test_suite.addTest(loader.loadTestsFromTestCase(TestServices))
    
    # run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(test_suite)
    
    # print summary
    print("\n" + "=" * 40)
    print(f"Tests run: {result.testsRun}")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")
    
    if result.failures:
        print("\nFailures:")
        for test, traceback in result.failures:
            print(f"  - {test}: {traceback}")
    
    if result.errors:
        print("\nErrors:")
        for test, traceback in result.errors:
            print(f"  - {test}: {traceback}")
    
    if result.wasSuccessful():
        print("\nAll tests passed!")
    else:
        print(f"\n{len(result.failures + result.errors)} test(s) failed")

if __name__ == '__main__':
    run_all_tests()
