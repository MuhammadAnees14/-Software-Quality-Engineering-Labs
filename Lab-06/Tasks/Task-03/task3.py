# Task 3
from datetime import datetime
import unittest
from selenium import webdriver
class TimestampedFailureTest(unittest.TestCase):
    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
    def save_failure_screenshot(self):
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
        filename = f"failure_{self._testMethodName}_{timestamp}.png"
        self.driver.save_screenshot(filename)
        print(f"Saved failure screenshot -> {filename}")
    def test_intentional_title_failure(self):
        try:
            self.driver.get("https://www.wikipedia.org")
            self.assertIn("NonExistentTitle", self.driver.title)
        except Exception:
            self.save_failure_screenshot()
            raise
    def tearDown(self):
        self.driver.quit()
if __name__ == "__main__":
    unittest.main(verbosity=2)