"""
Tests for Technical Design Tools
"""
import unittest
from tools.technical_design import create_technical_design, review_code_quality

class TestTechnicalDesignTools(unittest.TestCase):
    def test_create_technical_design(self):
        task = {"refined_title": "Implement User Auth"}
        design = create_technical_design(task)
        
        self.assertIsNotNone(design)
        self.assertEqual(design["task_title"], "Implement User Auth")

    def test_review_code_quality_approved(self):
        code = "import logging\nlogging.info('test')"
        result = review_code_quality(code)
        
        self.assertEqual(result["status"], "approved")

if __name__ == '__main__':
    unittest.main()
