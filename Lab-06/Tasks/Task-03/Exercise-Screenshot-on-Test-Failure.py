import os
OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "Output", "screenshots")
os.makedirs(OUT_DIR, exist_ok=True)
import unittest
from datetime import datetime
from selenium import webdriver


class ScreenshotOnFailureTest(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.set_window_size(1366, 768)

    def tearDown(self):
        self.driver.quit()

    def check(self, condition, message):
        # Run an assertion; if it fails, save a timestamped screenshot first
        try:
            self.assertTrue(condition, message)
        except AssertionError:
            timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
            file_path = os.path.join(OUT_DIR, f"task-03-failure-{self._testMethodName}-{timestamp}.png")
            self.driver.save_screenshot(file_path)
            print(f"\nTest failed -> screenshot saved: {os.path.basename(file_path)}")
            raise

    def test_1_title_passes(self):
        self.driver.get("https://www.wikipedia.org/")
        self.check("Wikipedia" in self.driver.title, "Title should contain 'Wikipedia'")

    def test_2_title_fails_on_purpose(self):
        # This test is meant to fail, to show the screenshot being saved
        self.driver.get("https://www.python.org/")
        self.check("Java" in self.driver.title, "Title should contain 'Java' (intentional failure)")


if __name__ == "__main__":
    unittest.main(verbosity=2)
