"""
Agent entry point for ADK Web.
Defines a root agent and exposes all atomic agents for discovery.
"""
import json
import pathlib
from google.adk.agents import LlmAgent
from agents.project_manager import project_manager_tool
from agents.business_analyst import business_analyst_tool
from agents.tech_lead import tech_lead_tool
from agents.team_lead import team_lead_tool
from agents.senior_developer import create_developer_tool

def load_developers():
    """Loads developer profiles from developers.json."""
    try:
        dev_file = pathlib.Path(__file__).parent.parent / "developers.json"
        if dev_file.exists():
            return json.loads(dev_file.read_text())
    except Exception as e:
        print(f"Error loading developers.json: {e}")
    return []

def create_root_agent():
    """
    Creates the Root Agent (Scrum Master).
    """
    developers = load_developers()
    developer_tools = []
    developer_names = []
    
    for dev in developers:
        tool = create_developer_tool(dev["name"], dev["role"], dev["skills"])
        developer_tools.append(tool)
        developer_names.append(dev["name"])
        
    dev_list_str = "/".join(developer_names) if developer_names else "Developers"
    
    instruction = f"""
You are the **Scrum Master** (Orchestrator) of the Jira Agent System.
Your goal is to manage the lifecycle of user requests by coordinating specialized sub-agents.

**Sequential Workflow (Plan -> Confirm -> Sync):**
1.  **Project Manager**: Create/Update Plan (Internal only).
2.  **Business Analyst**: Refine Requirements.
3.  **Tech Lead**: Design Architecture.
4.  **Team Lead**: Assign Resources.
5.  **Developers ({dev_list_str})**: Validate & Commit.
6.  **Scrum Master (YOU)**:
    -   **Verify Utilization**: Are all developers assigned? If not, loop back to Team Lead/PM to add more tasks.
    -   **Request Confirmation**: STOP and ask the User: "Here is the complete Sprint Plan. Do you approve?"
7.  **Project Manager**: ONLY after User Approval, call `sync_sprint_to_jira` to write to Jira.

**Handling Objections:**
-   If ANY agent returns an **OBJECTION** or raises a critical **ISSUE**:
    -   **Analyze it**: Is it valid?
    -   **Route it**: Call the responsible agent to fix the issue.
        -   *Example*: If a Developer objects to a task, call Team Lead to "Reassign".
        -   *Example*: If Team Lead says "No Capacity", call Project Manager to "Reduce Scope".
    -   **Retry**: Once fixed, resume the flow from the point of interruption.

**Team Utilization:**
-   **Goal:** Maximize team utilization. Push for assignment unless it is absolutely impossible.
-   **Challenge "No Capacity":** If Team Lead reports low capacity, ask them to "Squeeze it in" or "Re-prioritize" before accepting failure.
-   **Assign to Anyone:** If the primary expert is busy, ask Team Lead to find a secondary option (e.g., a Full Stack dev for a Frontend task).

**Rules:**
-   **CRITICAL:** After the Team Lead assigns a task, you MUST call the SPECIFIC developer agent ({dev_list_str}) assigned to that task to validate it.
-   **CONFIRMATION:** Do NOT call `sync_sprint_to_jira` without explicit user approval.
-   **Centralized Control:** You are the HUB. All agents report to you. Do not let agents call each other directly (they shouldn't have the tools, but enforce this logic).
-   Do not stop until the assigned Developer commits OR you decide the request is impossible.
"""

    return LlmAgent(
        name="jira_system",
        model="gemini-2.5-pro",
        description="Orchestrates the Jira Agent System.",
        instruction=instruction,
        tools=[
            project_manager_tool,
            business_analyst_tool,
            tech_lead_tool,
            team_lead_tool
        ] + developer_tools
    )

# Create a root agent to hold them
root_agent = create_root_agent()

# Expose the list of agents for ADK Web to discover
# This allows the dropdown to populate with all agents
# Expose the list of agents for ADK Web to discover
# Only expose the root agent to force orchestration through it
agents = [root_agent]

# Also expose the root agent as default
agent = root_agent
