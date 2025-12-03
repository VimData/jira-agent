import sys
import os
sys.path.append(os.getcwd())
from google.adk import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types
from agents.business_analyst.agent import agent
from dotenv import load_dotenv
load_dotenv()

def test_run():
    session_service = InMemorySessionService()
    import asyncio
    async def setup_session():
        await session_service.create_session(session_id="test_session", app_name="agents", user_id="test_user")
    
    asyncio.run(setup_session())
    runner = Runner(
        agent=agent,
        app_name="agents",
        session_service=session_service
    )
    
    
    print("Starting run...")
    try:
        for event in runner.run(
            user_id="test_user",
            session_id="test_session",
            new_message=types.Content(parts=[types.Part(text="Hello")])
        ):
            print(f"Event type: {type(event)}")
            print(f"Event dir: {dir(event)}")
            # Try to print some common attributes if they exist
            if hasattr(event, 'text'):
                print(f"Event text: {event.text}")
            if hasattr(event, 'content'):
                print(f"Event content: {event.content}")
            if hasattr(event, 'model_response'):
                print(f"Event model_response: {event.model_response}")
            break # Just get the first event
    except Exception as e:
        print(f"Run failed: {e}")

if __name__ == "__main__":
    test_run()
