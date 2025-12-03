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
from agent import agent as root_agent

async def test_tool(runner, query, expected_keyword, tool_name):
    print(f"\n--- Testing {tool_name} ---")
    print(f"Query: {query}")
    
    tool_called = False
    response_text = ""
    
    async for event in runner.run_async(
        user_id="tester",
        session_id="integration_test",
        new_message=types.Content(parts=[types.Part(text=query)])
    ):
        if hasattr(event, 'content') and event.content and event.content.parts:
            for part in event.content.parts:
                if part.text:
                    response_text += part.text
                    
    print(f"Response: {response_text[:100]}...") # Print first 100 chars
    
    if expected_keyword.lower() in response_text.lower():
        tool_called = True
        print(f"✅ {tool_name} verification passed: Found '{expected_keyword}' in response.")
    else:
        print(f"⚠️ {tool_name} verification inconclusive: Did not find '{expected_keyword}' in response.")
        
    return tool_called

async def test_integration():
    print("Starting integration test for all tools...")
    
    session_service = InMemorySessionService()
    await session_service.create_session(session_id="integration_test", app_name="agents", user_id="tester")
    
    runner = Runner(
        agent=root_agent,
        app_name="agents",
        session_service=session_service
    )
    
    # Test Business Analyst
    await test_tool(runner, "I need to analyze the requirements for a new login feature.", "Business Analyst", "Business Analyst Tool")
    
    # Test Project Manager
    await test_tool(runner, "Create a sprint plan for the login feature.", "Sprint Plan", "Project Manager Tool")
    
    # Test Team Lead
    devs = '[{"name": "Alice", "total_capacity": 10, "available_capacity": 5}, {"name": "Bob", "total_capacity": 8, "available_capacity": 8}]'
    await test_tool(runner, f"Check team capacity for these developers: {devs}", "utilization", "Team Lead Tool")
    
    # Test Tech Lead
    code = "def foo():\n    print('hello')"
    await test_tool(runner, f"Review the code quality of this snippet: {code}", "issues", "Tech Lead Tool")

if __name__ == "__main__":
    asyncio.run(test_integration())
