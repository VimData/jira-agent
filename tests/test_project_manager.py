"""
Tests for Project Management Tools
"""
import unittest
from tools.project_management import create_sprint_plan, sync_jira_sprint

class TestProjectManagementTools(unittest.TestCase):
    def test_create_sprint_plan(self):
        requirements = "Build a new dashboard"
        plan = create_sprint_plan(requirements)
        
        self.assertIsNotNone(plan)
        self.assertIn("sprint_id", plan)
        self.assertEqual(plan["goal"], "Implement core features based on requirements")
        self.assertEqual(len(plan["tasks"]), 3)

    def test_sync_jira_sprint_success(self):
        plan = create_sprint_plan("Test Req")
        result = sync_jira_sprint("SPRINT-001", plan)
        
        self.assertEqual(result["status"], "success")
        self.assertEqual(result["synced_tasks"], 3)

if __name__ == '__main__':
    unittest.main()
