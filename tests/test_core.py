import unittest
import core

class TestTool(unittest.TestCase):
    def test_behavior(self):
        self.assertIn('<EMAIL>', core.scrub_pii('Contact user@elnemer-ai.com'))

if __name__ == "__main__":
    unittest.main()
