"""
Main entry point for Jira Agent System.
Registers all atomic agents for ADK Web.
"""
import logging
from google.adk.runtime import start_dev_ui
from agents.project_manager import create_project_manager_agent
from agents.business_analyst import create_business_analyst_agent
from agents.tech_lead import create_tech_lead_agent
from agents.team_lead import create_team_lead_agent

# Configure logging
logging.basicConfig(level=logging.INFO)

# Instantiate agents
project_manager = create_project_manager_agent()
business_analyst = create_business_analyst_agent()
tech_lead = create_tech_lead_agent()
team_lead = create_team_lead_agent()

# List of agents to expose in the UI
agents = [
    project_manager,
    business_analyst,
    tech_lead,
    team_lead
]

if __name__ == "__main__":
    print("Starting ADK Dev UI with agents:", [a.name for a in agents])
    # Start the Dev UI with the list of agents
    start_dev_ui(agents=agents)
