"""
Team Lead Agent (ADK Compliant)
"""
from google.adk.agents import LlmAgent
import pathlib
from tools.team_management import check_team_capacity, assign_task
from tools.jira_tool import get_issue, search_issues, update_issue

def create_team_lead_agent():
    """
    Creates the Team Lead agent.
    """
    instruction_path = pathlib.Path(__file__).parent / "prompt.md"
    instruction = instruction_path.read_text()
    
    return LlmAgent(
        name="team_lead",
        model="gemini-2.5-flash",
        description="Responsible for team capacity and task assignment.",
        instruction=instruction,
        tools=[
            check_team_capacity, 
            assign_task,
            get_issue,
            search_issues,
            update_issue
        ]
    )

# Expose for ADK Web
agent = create_team_lead_agent()

from google.adk.tools import AgentTool

team_lead_tool = AgentTool(
    agent=agent,
    skip_summarization=False
)
