"""
Tests for Agent Instantiation
Verifies that all agents can be created with their tools.
"""
import unittest
from unittest.mock import MagicMock
import sys

# Mock google.adk if not installed, to verify structure
try:
    import google.adk
except ImportError:
    sys.modules["google.adk"] = MagicMock()
    mock_agents = MagicMock()
    sys.modules["google.adk.agents"] = mock_agents
    
    def llm_agent_side_effect(name, **kwargs):
        m = MagicMock()
        m.name = name
        m.tools = kwargs.get('tools', [])
        return m
        
    mock_agents.LlmAgent = MagicMock(side_effect=llm_agent_side_effect)

from agents.project_manager import create_project_manager_agent
from agents.business_analyst import create_business_analyst_agent
from agents.tech_lead import create_tech_lead_agent
from agents.team_lead import create_team_lead_agent

class TestAgentInstantiation(unittest.TestCase):
    def test_create_project_manager(self):
        agent = create_project_manager_agent()
        self.assertIsNotNone(agent)
        self.assertEqual(agent.name, "project_manager")
        self.assertEqual(len(agent.tools), 2)

    def test_create_business_analyst(self):
        agent = create_business_analyst_agent()
        self.assertIsNotNone(agent)
        self.assertEqual(agent.name, "business_analyst")
        self.assertEqual(len(agent.tools), 2)

    def test_create_tech_lead(self):
        agent = create_tech_lead_agent()
        self.assertIsNotNone(agent)
        self.assertEqual(agent.name, "tech_lead")
        self.assertEqual(len(agent.tools), 2)

    def test_create_team_lead(self):
        agent = create_team_lead_agent()
        self.assertIsNotNone(agent)
        self.assertEqual(agent.name, "team_lead")
        self.assertEqual(len(agent.tools), 2)

if __name__ == '__main__':
    unittest.main()
