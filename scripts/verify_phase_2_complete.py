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

async def verify_phase_2_complete():
    print("Starting Final Phase 2 Verification...")
    
    session_service = InMemorySessionService()
    await session_service.create_session(session_id="phase2_final", app_name="agents", user_id="tester")
    
    runner = Runner(
        agent=root_agent,
        app_name="agents",
        session_service=session_service
    )
    
    # Scenario: Standard Feature Request
    # We expect: PM -> BA -> Tech Lead -> Team Lead -> Developer (Frontend)
    query = """
    I need to add a 'Dark Mode' toggle to the user settings page.
    Requirements:
    1.  User clicks a toggle switch.
    2.  Theme changes to dark mode immediately.
    3.  Preference is saved in local storage.
    4.  Use React Context API.
    
    Please plan and assign this to a Frontend Developer.
    """
    print(f"\nQuery: {query}")
    
    response_text = ""
    tool_calls = []
    
    async for event in runner.run_async(
        user_id="tester",
        session_id="phase2_final",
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
    
    # Verification Criteria
    required_roles = ["project_manager", "business_analyst", "tech_lead", "team_lead"]
    missing_roles = [role for role in required_roles if role not in tool_calls]
    
    if missing_roles:
        print(f"❌ Failed: Missing calls to {missing_roles}")
    else:
        print("✅ Core Orchestration Verified (PM -> BA -> Tech Lead -> Team Lead).")
        
    # Check for Developer Assignment
    # Expecting Sanskriti or Harsh (Frontend)
    frontend_devs = ["sanskriti_pandey", "harsh_panchal", "bob"] # Bob is mock, others are real
    assigned_dev = next((dev for dev in frontend_devs if dev in tool_calls), None)
    
    if assigned_dev:
        print(f"✅ Dynamic Assignment Verified: Assigned to {assigned_dev}.")
    else:
        print(f"⚠️ Note: No specific Frontend Developer called. Tool calls: {tool_calls}")

if __name__ == "__main__":
    asyncio.run(verify_phase_2_complete())
