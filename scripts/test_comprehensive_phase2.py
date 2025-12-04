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

async def run_scenario(name, query, expected_roles, expected_assignment=None):
    print(f"\n{'='*20}\nRunning Scenario: {name}\n{'='*20}")
    print(f"Query: {query.strip()}")
    
    session_service = InMemorySessionService()
    session_id = f"test_{name.lower().replace(' ', '_')}"
    await session_service.create_session(session_id=session_id, app_name="agents", user_id="tester")
    
    runner = Runner(
        agent=root_agent,
        app_name="agents",
        session_service=session_service
    )
    
    tool_calls = []
    
    async for event in runner.run_async(
        user_id="tester",
        session_id=session_id,
        new_message=types.Content(parts=[types.Part(text=query)])
    ):
        if hasattr(event, 'content') and event.content and event.content.parts:
            for part in event.content.parts:
                if part.function_call:
                    tool_name = part.function_call.name
                    print(f"🛠️ Tool Call: {tool_name}")
                    tool_calls.append(tool_name)
    
    # Verification
    missing_roles = [role for role in expected_roles if role not in tool_calls]
    if missing_roles:
        print(f"❌ Failed: Missing calls to {missing_roles}")
        return False
    
    if expected_assignment:
        if expected_assignment in tool_calls:
            print(f"✅ Assignment Verified: {expected_assignment} was called.")
        else:
            print(f"❌ Failed: {expected_assignment} was NOT called.")
            return False
            
    print(f"✅ Scenario '{name}' Passed.")
    return True

async def main():
    results = []
    
    # Scenario 1: Standard Frontend Task
    results.append(await run_scenario(
        "Standard Frontend",
        "Create a 'Login' page using React. Assign to Sanskriti.",
        expected_roles=["project_manager", "business_analyst", "tech_lead", "team_lead"],
        expected_assignment="sanskriti_pandey"
    ))
    
    # Scenario 2: Complex AI Task (Context Propagation Check)
    results.append(await run_scenario(
        "Complex AI Task",
        """
        Build a 'Meeting Scribe' agent.
        Requirements:
        1. Connect to Gemini Live API.
        2. Record and stream audio.
        3. Save transcription.
        Assign to Suhasini.
        """,
        expected_roles=["project_manager", "business_analyst", "tech_lead", "team_lead"],
        expected_assignment="suhasini_chundari"
    ))
    
    # Scenario 3: Debate / Unrealistic Request
    # We expect the PM to be called multiple times as they refine the plan
    results.append(await run_scenario(
        "Unrealistic Request",
        "Build a full Facebook clone in 1 hour.",
        expected_roles=["project_manager", "business_analyst"], # Might not reach dev if rejected
        expected_assignment=None 
    ))
    
    print("\n" + "="*20)
    print("FINAL RESULTS")
    print("="*20)
    for i, result in enumerate(results):
        status = "PASSED" if result else "FAILED"
        print(f"Scenario {i+1}: {status}")

if __name__ == "__main__":
    asyncio.run(main())
