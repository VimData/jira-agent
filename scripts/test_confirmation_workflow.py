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

async def verify_confirmation_workflow():
    print("Starting Confirmation Workflow Verification...")
    
    session_service = InMemorySessionService()
    await session_service.create_session(session_id="test_confirm", app_name="agents", user_id="tester")
    
    runner = Runner(
        agent=root_agent,
        app_name="agents",
        session_service=session_service
    )
    
    # Step 1: Initial Request
    query = """
    Create a 'Logout' button for project 'PROJ'.
    (Note: 'PROJ' is the correct key. Proceed with it.)
    Requirements: 
    1. Place in top right header. 
    2. On click, call POST /api/logout. 
    3. Clear local storage token. 
    4. Redirect to /login. 
    Assign to Sanskriti.
    """
    print(f"\nUser: {query}")
    
    waiting_for_confirmation = False
    
    async for event in runner.run_async(
        user_id="tester",
        session_id="test_confirm",
        new_message=types.Content(parts=[types.Part(text=query)])
    ):
        if hasattr(event, 'content') and event.content and event.content.parts:
            for part in event.content.parts:
                if part.text:
                    print(f"Agent: {part.text}")
                    if "approve" in part.text.lower() or "confirm" in part.text.lower():
                        waiting_for_confirmation = True
                if part.function_call:
                    print(f"🛠️ Tool Call: {part.function_call.name}")
                    if part.function_call.name == "sync_sprint_to_jira":
                        print("❌ Error: Agent tried to sync WITHOUT confirmation!")
                        return

    if waiting_for_confirmation:
        print("\n✅ Agent stopped and asked for confirmation.")
        
        # Step 2: User Approves
        approval = "Yes, I approve. Sync it."
        print(f"\nUser: {approval}")
        
        synced = False
        async for event in runner.run_async(
            user_id="tester",
            session_id="test_confirm",
            new_message=types.Content(parts=[types.Part(text=approval)])
        ):
            if hasattr(event, 'content') and event.content and event.content.parts:
                for part in event.content.parts:
                    if part.function_call:
                        print(f"🛠️ Tool Call: {part.function_call.name}")
                        if part.function_call.name == "sync_sprint_to_jira":
                            synced = True
                            
        if synced:
            print("✅ Agent synced AFTER confirmation.")
        else:
            print("❌ Agent did NOT sync after confirmation.")
            
    else:
        print("❌ Agent did NOT ask for confirmation.")

if __name__ == "__main__":
    asyncio.run(verify_confirmation_workflow())
