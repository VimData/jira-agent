"""
Agent entry point for ADK Web.
Defines a root agent and exposes all atomic agents for discovery.
"""
from google.adk.agents import LlmAgent
from agents.project_manager import agent as pm_agent, project_manager_tool
from agents.business_analyst import agent as ba_agent, business_analyst_tool
from agents.tech_lead import agent as tech_agent, tech_lead_tool
from agents.team_lead import agent as team_agent, team_lead_tool

# Create a root agent to hold them
root_agent = LlmAgent(
    name="jira_system",
    model="gemini-2.5-flash",
    description="Root agent for Jira Agent System",
    instruction="You are the coordinator. Route user requests to the appropriate specialist agent.",
    tools=[project_manager_tool, business_analyst_tool, tech_lead_tool, team_lead_tool]
)

# Expose the list of agents for ADK Web to discover
# This allows the dropdown to populate with all agents
# Expose the list of agents for ADK Web to discover
# Only expose the root agent to force orchestration through it
agents = [root_agent]

# Also expose the root agent as default
agent = root_agent
