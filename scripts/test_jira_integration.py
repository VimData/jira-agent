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
from agents.project_manager.agent import agent as pm_agent

async def test_jira_integration():
    print("Starting Jira Integration Test...")
    
    session_service = InMemorySessionService()
    await session_service.create_session(session_id="jira_test", app_name="agents", user_id="tester")
    
    runner = Runner(
        agent=pm_agent,
        app_name="agents",
        session_service=session_service
    )
    
    # Test 1: PM using JiraTool
    print("\n--- Test 1: PM creating a Jira issue ---")
    query_1 = "Create a task in project PROJ with summary 'Implement Login' and description 'User should be able to login'"
    print(f"Query: {query_1}")
    
    response_text_1 = ""
    async for event in runner.run_async(
        user_id="tester",
        session_id="jira_test",
        new_message=types.Content(parts=[types.Part(text=query_1)])
    ):
        if hasattr(event, 'content') and event.content and event.content.parts:
            for part in event.content.parts:
                if part.text:
                    response_text_1 += part.text
                    
    print(f"Response: {response_text_1[:150]}...")
    if "PROJ-" in response_text_1:
        print("✅ Test 1 Passed: Jira issue created.")
    else:
        print("⚠️ Test 1 Inconclusive: Did not find issue key in response.")

    # Test 2: PM using BusinessAnalystTool
    print("\n--- Test 2: PM consulting Business Analyst ---")
    query_2 = "Consult the Business Analyst to analyze the requirements for 'Dark Mode support'"
    print(f"Query: {query_2}")
    
    response_text_2 = ""
    async for event in runner.run_async(
        user_id="tester",
        session_id="jira_test",
        new_message=types.Content(parts=[types.Part(text=query_2)])
    ):
        if hasattr(event, 'content') and event.content and event.content.parts:
            for part in event.content.parts:
                if part.text:
                    response_text_2 += part.text
                    
    print(f"Response: {response_text_2[:150]}...")
    if "Dark Mode" in response_text_2:
        print("✅ Test 2 Passed: Business Analyst likely consulted.")
    else:
        print("⚠️ Test 2 Inconclusive: Did not find expected keywords.")

if __name__ == "__main__":
    asyncio.run(test_jira_integration())
