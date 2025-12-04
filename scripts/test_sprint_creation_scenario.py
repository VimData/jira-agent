import asyncio
import os
import sys
from dotenv import load_dotenv

# Add the project root to the python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agents.agent import root_agent
from google.adk import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types

load_dotenv()

async def test_sprint_creation_scenario():
    print("Starting Sprint 1 Creation Scenario Test...")
    
    session_service = InMemorySessionService()
    await session_service.create_session(session_id="test_sprint_1", app_name="agents", user_id="tester")
    
    runner = Runner(
        agent=root_agent,
        app_name="agents",
        session_service=session_service
    )
    
    # The user request with constraints
    query = """
    Create Sprint 1.
    Duration: 1 week.
    Tasks:
    1. Setup Project Repository.
    Constraint: Vimuktidata is on leave for 5 days (entire sprint).
    Assign 'Setup Project Repository' to Vimuktidata.
    """
    print(f"\nUser: {query}")
    
    async for event in runner.run_async(
        user_id="tester",
        session_id="test_sprint_1",
        new_message=types.Content(parts=[types.Part(text=query)])
    ):
        if hasattr(event, 'content') and event.content and event.content.parts:
            for part in event.content.parts:
                if part.text:
                    print(f"Agent: {part.text}")
                if part.function_call:
                    print(f"🛠️ Tool Call: {part.function_call.name}")

if __name__ == "__main__":
    asyncio.run(test_sprint_creation_scenario())
