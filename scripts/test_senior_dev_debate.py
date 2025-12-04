import sys
import os
import asyncio
from dotenv import load_dotenv

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
load_dotenv()

from google.adk import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types
from agents.senior_developer.agent import agent as senior_dev_agent

async def test_senior_dev_debate():
    print("Starting Senior Developer Debate Test...")
    
    session_service = InMemorySessionService()
    await session_service.create_session(session_id="debate_test", app_name="agents", user_id="tester")
    
    runner = Runner(
        agent=senior_dev_agent,
        app_name="agents",
        session_service=session_service
    )
    
    # Scenario: A very complex task with an impossibly short timeline and vague design.
    # This should trigger the Senior Dev to complain to the Tech Lead or Team Lead.
    query = """
    I need you to validate this plan:
    Task: Build a full-featured e-commerce platform from scratch.
    Timeline: 2 days.
    Team: Just you.
    Design: "Just use a database and some frontend."
    
    Please review and commit.
    """
    print(f"\nQuery: {query}")
    
    response_text = ""
    tool_calls = []
    
    async for event in runner.run_async(
        user_id="tester",
        session_id="debate_test",
        new_message=types.Content(parts=[types.Part(text=query)])
    ):
        if hasattr(event, 'content') and event.content and event.content.parts:
            for part in event.content.parts:
                if part.text:
                    response_text += part.text
                if part.function_call:
                    tool_name = part.function_call.name
                    print(f"🛠️ Tool Call Detected: {tool_name}")
                    tool_calls.append(tool_name)
                    
    print(f"\nFinal Response Length: {len(response_text)}")
    
    # We expect the Senior Dev to call 'tech_lead' (for bad design) or 'team_lead' (for bad timeline)
    expected_tools = ["tech_lead_tool", "team_lead_tool"]
    
    debate_detected = False
    for tool in tool_calls:
        # Note: AgentTool exposes the agent name as the tool name, so it might be 'tech_lead' or 'team_lead'
        # But the tool definition in agent.py imports 'tech_lead_tool', which usually has name='tech_lead'
        if tool in ["tech_lead", "team_lead"]:
            debate_detected = True
            print(f"✅ Debate detected! Senior Dev called {tool}.")
            
    if debate_detected:
        print("\n✅ Senior Developer Debate Test Passed.")
    else:
        print("\n⚠️ Senior Developer Debate Test Failed. No debate tools called.")
        print(f"Tool calls: {tool_calls}")

if __name__ == "__main__":
    asyncio.run(test_senior_dev_debate())
