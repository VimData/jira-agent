"""
Business Analyst Agent (ADK Compliant)
"""
from google.adk.agents import LlmAgent
import pathlib
from tools.business_analysis import analyze_task
from tools.jira_tool import get_issue, search_issues, get_epics, get_sprints, get_project_users

def create_business_analyst_agent():
    """
    Creates the Business Analyst agent.
    """
    instruction_path = pathlib.Path(__file__).parent / "prompt.md"
    instruction = instruction_path.read_text()
    
    return LlmAgent(
        name="business_analyst",
        model="gemini-2.5-flash",
        description="Responsible for requirements analysis and task refinement.",
        instruction=instruction,
        tools=[
            analyze_task,
            get_issue,
            search_issues,
            get_epics,
            get_sprints,
            get_project_users
        ]
    )

# Expose for ADK Web
agent = create_business_analyst_agent()

from google.adk.tools import AgentTool

business_analyst_tool = AgentTool(
    agent=agent,
    skip_summarization=False
)
