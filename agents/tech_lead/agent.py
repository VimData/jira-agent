"""
Tech Lead Agent (ADK Compliant)
"""
from google.adk.agents import LlmAgent
import pathlib
from tools.technical_design import create_technical_design, review_code_quality
from tools.jira_tool import get_issue, search_issues, get_epics, get_sprints, get_project_users

def create_tech_lead_agent():
    """
    Creates the Tech Lead agent.
    """
    instruction_path = pathlib.Path(__file__).parent / "prompt.md"
    instruction = instruction_path.read_text()
    
    return LlmAgent(
        name="tech_lead",
        model="gemini-2.5-flash",
        description="Responsible for technical design and code quality.",
        instruction=instruction,
        tools=[
            create_technical_design, 
            review_code_quality,
            get_issue,
            search_issues,
            get_epics,
            get_sprints,
            get_project_users
        ]
    )

# Expose for ADK Web
agent = create_tech_lead_agent()

from google.adk.tools import AgentTool

tech_lead_tool = AgentTool(
    agent=agent,
    skip_summarization=False
)
