"""
Project Manager Agent (ADK Compliant)
"""
from google.adk.agents import LlmAgent
import pathlib
from tools.project_management import create_sprint_plan, sync_jira_sprint
from tools.jira_tool import get_issue, search_issues, create_issue, update_issue
from agents.business_analyst import business_analyst_tool

def create_project_manager_agent():
    """
    Creates the Project Manager agent.
    """
    instruction_path = pathlib.Path(__file__).parent / "prompt.md"
    instruction = instruction_path.read_text()
    
    return LlmAgent(
        name="project_manager",
        model="gemini-2.5-flash",
        description="Responsible for sprint planning and task tracking.",
        instruction=instruction,
        tools=[
            create_sprint_plan, 
            sync_jira_sprint,
            get_issue,
            search_issues,
            create_issue,
            update_issue,
            business_analyst_tool
        ]
    )

# Expose for ADK Web
agent = create_project_manager_agent()

from google.adk.tools import AgentTool

project_manager_tool = AgentTool(
    agent=agent,
    skip_summarization=False
)
