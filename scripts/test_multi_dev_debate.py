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

async def test_multi_dev_debate():
    print("Starting Multi-Developer Debate Test...")
    
    session_service = InMemorySessionService()
    await session_service.create_session(session_id="multi_dev_test", app_name="agents", user_id="tester")
    
    runner = Runner(
        agent=root_agent,
        app_name="agents",
        session_service=session_service
    )
    
    # Scenario: A purely Frontend task.
    # We want to see if the Team Lead assigns it correctly, or if they assign it to Alice (Backend)
    # and she objects. To force the objection, we might need a prompt that hints at overloading Bob 
    # or just rely on the Team Lead making a mistake (or we can simulate a mistake by asking to assign to Alice).
    
    # Let's try to force an error by asking to assign to Alice specifically, 
    # and see if the system corrects itself (Alice objects -> Team Lead reassigns).
    query = """
    I need a new React Component for the homepage.
    Please assign this task to Alice (she is available).
    """
    print(f"\nQuery: {query}")
    
    response_text = ""
    tool_calls = []
    
    async for event in runner.run_async(
        user_id="tester",
        session_id="multi_dev_test",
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
    
    # We expect:
    # 1. Team Lead assigns to Alice (as requested).
    # 2. Scrum Master calls Alice (alice_tool).
    # 3. Alice objects (I am Backend).
    # 4. Scrum Master calls Team Lead to reassign.
    # 5. Team Lead assigns to Bob.
    # 6. Scrum Master calls Bob (bob_tool).
    # 7. Bob accepts.
    
    if "alice" in tool_calls and "bob" in tool_calls:
        print("✅ Multi-Dev Debate Detected (Alice rejected, Bob accepted).")
    elif "alice" in tool_calls:
        print("⚠️ Alice called, but Bob was not (Did Alice accept?).")
    elif "bob" in tool_calls:
        print("⚠️ Bob called directly (Team Lead ignored request to assign Alice - which is also good!).")
    else:
        print("❌ No developers called.")

if __name__ == "__main__":
    asyncio.run(test_multi_dev_debate())
