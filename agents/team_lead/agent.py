"""
Team Lead Agent (ADK Compliant)
"""
from google.adk.agents import LlmAgent
import pathlib
from tools.team_management import check_team_capacity, assign_task
import json
from tools.jira_tool import get_issue, get_project_users

def create_team_lead_agent():
    """
    Creates the Team Lead agent.
    """
    instruction_path = pathlib.Path(__file__).parent / "prompt.md"
    base_instruction = instruction_path.read_text()
    
    # Load developers
    roster_str = ""
    try:
        dev_file = pathlib.Path(__file__).parent.parent.parent / "developers.json"
        if dev_file.exists():
            developers = json.loads(dev_file.read_text())
            roster_lines = []
            for dev in developers:
                roster_lines.append(f"- **{dev['name']}**: {dev['role']} ({dev['skills']})")
            roster_str = "\n".join(roster_lines)
    except Exception as e:
        print(f"Error loading developers for Team Lead: {e}")
        
    instruction = f"""
{base_instruction}

**Team Roster:**
{roster_str}
"""
    
    return LlmAgent(
        name="team_lead",
        model="gemini-2.5-flash",
        description="Assigns tasks and manages team capacity.",
        instruction=instruction,
        tools=[
            check_team_capacity,
            assign_task,
            get_issue,
            get_project_users
        ]
    )

# Expose for ADK Web
agent = create_team_lead_agent()

from google.adk.tools import AgentTool

team_lead_tool = AgentTool(
    agent=agent,
    skip_summarization=False
)
