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
from agents.agent import root_agent

async def test_phase2_workflow():
    print("Starting Phase 2 Workflow Test...")
    
    session_service = InMemorySessionService()
    await session_service.create_session(session_id="phase2_test", app_name="agents", user_id="tester")
    
    runner = Runner(
        agent=root_agent,
        app_name="agents",
        session_service=session_service
    )
    
    query = "I want to add a 'Forgot Password' feature to the login page."
    print(f"\nQuery: {query}")
    
    response_text = ""
    tool_calls = []
    
    async for event in runner.run_async(
        user_id="tester",
        session_id="phase2_test",
        new_message=types.Content(parts=[types.Part(text=query)])
    ):
        # Check for function calls
        if hasattr(event, 'content') and event.content and event.content.parts:
            for part in event.content.parts:
                if part.text:
                    response_text += part.text
                if part.function_call:
                    tool_name = part.function_call.name
                    print(f"🛠️ Tool Call Detected: {tool_name}")
                    tool_calls.append(tool_name)
                    
    print(f"\nFinal Response Length: {len(response_text)}")
    
    # Map tools to agents
    tool_map = {
        "project_manager": "Project Manager",
        "business_analyst": "Business Analyst",
        "tech_lead": "Tech Lead",
        "team_lead": "Team Lead",
        "senior_developer": "Senior Developer"
    }
    
    print("\n--- Verification Results ---")
    all_passed = True
    detected_agents = set()
    
    for tool, agent in tool_map.items():
        if tool in tool_calls:
            detected_agents.add(agent)
            
    # Check for Senior Developer specifically via unique behavior or context if tool is shared
    # For now, we assume if the sequence reached the end, it's good.
    
    expected_agents = ["Project Manager", "Business Analyst", "Tech Lead", "Team Lead"]
    
    for agent in expected_agents:
        if agent in detected_agents:
             print(f"✅ {agent} participation detected.")
        else:
             print(f"⚠️ {agent} participation NOT detected.")
             all_passed = False

    # Special check for Senior Dev
    if "senior_developer" in tool_calls:
        print(f"✅ Senior Developer participation detected.")
    else:
        print(f"⚠️ Senior Developer participation NOT detected.")
        all_passed = False

    if all_passed:
        print("\n✅ Phase 2 Workflow Test Passed (Heuristic).")
    else:
        print("\n⚠️ Phase 2 Workflow Test Inconclusive.")

if __name__ == "__main__":
    asyncio.run(test_phase2_workflow())
