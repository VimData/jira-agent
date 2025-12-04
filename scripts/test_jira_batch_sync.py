import sys
import os
from dotenv import load_dotenv

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
load_dotenv()

from tools.jira_tool import sync_sprint_to_jira

def test_batch_sync():
    print("Testing Jira Batch Sync...")
    
    project_key = os.getenv("JIRA_PROJECT", "EAG")
    sprint_name = "SPRINT-TEST-BATCH-001"
    
    tasks = [
        {
            "summary": "Batch Task 1: Setup Environment",
            "description": "Install dependencies.",
            "type": "Task"
        },
        {
            "summary": "Batch Task 2: Create Database",
            "description": "Postgres setup.",
            "type": "Task"
        }
    ]
    
    import json
    print(f"\nSyncing {len(tasks)} tasks to {project_key}...")
    result = sync_sprint_to_jira(project_key, sprint_name, json.dumps(tasks))
    
    if result.get("status") == "completed" or result.get("status") == "success":
        print(f"✅ Sync Successful!")
        print(f"   Created Issues: {result.get('created_issues')}")
        print(f"   Errors: {result.get('error_count')}")
    else:
        print(f"❌ Sync Failed: {result}")

if __name__ == "__main__":
    test_batch_sync()
