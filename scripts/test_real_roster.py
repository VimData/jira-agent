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

async def test_real_roster():
    print("Starting Real Roster Test...")
    
    session_service = InMemorySessionService()
    await session_service.create_session(session_id="real_roster_test", app_name="agents", user_id="tester")
    
    runner = Runner(
        agent=root_agent,
        app_name="agents",
        session_service=session_service
    )
    
    # Scenario: AI Task for Suhasini with detailed requirements
    query = """
    I need to implement an AI chatbot feature using Gemini.
    Requirements:
    1.  User types a message in a chat window.
    2.  Backend sends the message to Gemini API.
    3.  Gemini response is displayed to the user.
    4.  History is saved in a local database.
    5.  Use Python for backend and React for frontend.
    
    Please assign this task to Suhasini Chundari (AI Developer).
    """
    print(f"\nQuery: {query}")
    
    response_text = ""
    tool_calls = []
    
    async for event in runner.run_async(
        user_id="tester",
        session_id="real_roster_test",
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
    
    # We expect 'suhasini_chundari' (or similar normalized name) to be called.
    # The factory normalizes names: name.lower().replace(" ", "_")
    expected_tool = "suhasini_chundari"
    
    if expected_tool in tool_calls:
        print(f"✅ Real Roster Verified: {expected_tool} was called.")
    else:
        print(f"❌ Real Roster Failed: {expected_tool} was NOT called.")
        print(f"Tool calls: {tool_calls}")

if __name__ == "__main__":
    asyncio.run(test_real_roster())
