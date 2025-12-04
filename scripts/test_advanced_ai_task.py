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

async def test_advanced_ai_task():
    print("Starting Advanced AI Task Verification...")
    
    session_service = InMemorySessionService()
    await session_service.create_session(session_id="adv_ai_test", app_name="agents", user_id="tester")
    
    runner = Runner(
        agent=root_agent,
        app_name="agents",
        session_service=session_service
    )
    
    # Scenario: Advanced AI Task
    query = """
    I need to build a new ADK Agent.
    Feature: "Meeting Scribe"
    Capabilities:
    1. Connect to Gemini Live API (WebRTC).
    2. Record audio from the microphone.
    3. Stream audio to Gemini.
    4. Receive real-time transcription.
    5. Save the transcription to a markdown file.
    
    This is a complex AI task. Please plan, design, and assign it to the most suitable AI expert on the team.
    """
    print(f"\nQuery: {query}")
    
    response_text = ""
    tool_calls = []
    
    async for event in runner.run_async(
        user_id="tester",
        session_id="adv_ai_test",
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
    
    # Verification Criteria:
    # 1. PM, BA, Tech Lead, Team Lead must be called.
    # 2. Suhasini (AI Developer) should ideally be assigned.
    
    required_agents = ["project_manager", "business_analyst", "tech_lead", "team_lead"]
    missing_agents = [agent for agent in required_agents if agent not in tool_calls]
    
    if missing_agents:
        print(f"❌ Failed: Missing calls to {missing_agents}")
    else:
        print("✅ Core agents called.")
        
    # Check for Suhasini
    if "suhasini_chundari" in tool_calls:
        print("✅ Success: Suhasini Chundari (AI Expert) was assigned and validated the task.")
    else:
        print(f"⚠️ Note: Suhasini was not called. Assigned agents: {[t for t in tool_calls if t not in required_agents]}")

if __name__ == "__main__":
    asyncio.run(test_advanced_ai_task())
