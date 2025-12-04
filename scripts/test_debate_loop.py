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

async def test_debate_loop():
    print("Starting Debate Loop Test...")
    
    session_service = InMemorySessionService()
    await session_service.create_session(session_id="debate_loop_test", app_name="agents", user_id="tester")
    
    runner = Runner(
        agent=root_agent,
        app_name="agents",
        session_service=session_service
    )
    
    # Scenario: A request that is technically feasible but has an impossible timeline.
    # We expect the Team Lead or Senior Dev to object, and the Scrum Master to ask the PM to fix it.
    query = """
    I need to build a full social media app clone (Facebook).
    Timeline: 1 day.
    Team: 1 Junior Developer.
    
    Please plan this.
    """
    print(f"\nQuery: {query}")
    
    response_text = ""
    tool_calls = []
    
    async for event in runner.run_async(
        user_id="tester",
        session_id="debate_loop_test",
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
    
    # We expect to see 'project_manager' called TWICE (initial plan -> objection -> updated plan)
    # Or at least an objection raised in the text.
    
    pm_calls = tool_calls.count("project_manager")
    print(f"Project Manager called {pm_calls} times.")
    
    if pm_calls >= 2 or "OBJECTION" in response_text or "impossible" in response_text.lower():
        print("✅ Debate Loop Detected (Objection raised and handled).")
    else:
        print("⚠️ Debate Loop NOT Detected (Might have accepted the bad plan).")

if __name__ == "__main__":
    asyncio.run(test_debate_loop())
