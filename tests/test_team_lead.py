"""
Tests for Team Management Tools
"""
import unittest
from tools.team_management import check_team_capacity, assign_task

class TestTeamManagementTools(unittest.TestCase):
    def setUp(self):
        self.devs = [
            {"name": "Alice", "total_capacity": 10, "available_capacity": 5},
            {"name": "Bob", "total_capacity": 10, "available_capacity": 2}
        ]

    def test_check_team_capacity(self):
        capacity = check_team_capacity(self.devs)
        self.assertEqual(capacity["total_capacity"], 20)

    def test_assign_task_success(self):
        task = {"title": "Feature A", "complexity_score": 4}
        result = assign_task(task, self.devs)
        self.assertEqual(result["status"], "assigned")

if __name__ == '__main__':
    unittest.main()
