"""
Senior Developer Agent (ADK Compliant)
"""
from google.adk.agents import LlmAgent
import pathlib
from tools.technical_design import review_code_quality
from tools.jira_tool import get_issue

from google.adk.tools import AgentTool

def create_developer_agent(name: str, role: str, skills: str):
    """
    Creates a specific Developer agent.
    """
    instruction_path = pathlib.Path(__file__).parent / "prompt.md"
    base_instruction = instruction_path.read_text()
    
    # Inject persona into prompt
    instruction = f"""
You are **{name}**, a **{role}**.
**Skills:** {skills}

{base_instruction}
"""
    
    return LlmAgent(
        name=name.lower().replace(" ", "_"),
        model="gemini-2.5-flash",
        description=f"Developer agent representing {name} ({role}).",
        instruction=instruction,
        tools=[
            review_code_quality,
            get_issue
        ]
    )

def create_developer_tool(name: str, role: str, skills: str):
    """
    Creates an AgentTool for a specific developer.
    """
    agent = create_developer_agent(name, role, skills)
    return AgentTool(
        agent=agent,
        skip_summarization=False
    )

# Default "Senior Developer" for backward compatibility if needed, 
# but we will use specific tools in the root agent.
agent = create_developer_agent("Senior Developer", "Validator", "Generalist")
senior_developer_tool = AgentTool(agent=agent)
