"""
Tests for Business Analysis Tools
"""
import unittest
from tools.business_analysis import analyze_task, conduct_walkthrough

class TestBusinessAnalysisTools(unittest.TestCase):
    def test_analyze_task(self):
        task_desc = "Create User Profile"
        refined = analyze_task(task_desc)
        
        self.assertIsNotNone(refined)
        self.assertEqual(refined["original_task"], task_desc)
        self.assertTrue(refined["refined_title"].startswith("Implement:"))

    def test_conduct_walkthrough_approved(self):
        task = {
            "refined_title": "Implement: Login",
            "acceptance_criteria": ["Valid login"]
        }
        result = conduct_walkthrough(task)
        
        self.assertEqual(result["status"], "approved")

if __name__ == '__main__':
    unittest.main()
