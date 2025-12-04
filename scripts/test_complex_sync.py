import sys
import os
import json
from dotenv import load_dotenv

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
load_dotenv()

from tools.jira_tool import sync_sprint_to_jira

def test_complex_sync():
    print("Testing Complex Field Sync...")
    
    project_key = os.getenv("JIRA_PROJECT", "EAG")
    # Note: Ensure this sprint exists or the script will warn but still create issues
    sprint_name = "SPRINT-TEST-COMPLEX-001" 
    
    tasks = [
        {
            "summary": "Complex Task 1: High Priority Feature",
            "description": "This task has priority, labels, and estimate.",
            "type": "Task",
            "priority": "High",
            "labels": ["backend", "urgent"],
            "estimate": "1d 4h"
        },
        {
            "summary": "Complex Task 2: Frontend Polish",
            "description": "This task has labels and estimate.",
            "type": "Task",
            "priority": "Medium",
            "labels": ["frontend", "ui"],
            "estimate": "4h"
        }
    ]
    
    print(f"\nSyncing {len(tasks)} complex tasks to {project_key}...")
    result = sync_sprint_to_jira(project_key, sprint_name, json.dumps(tasks))
    
    if result.get("status") == "completed":
        print(f"✅ Sync Successful!")
        print(f"   Created Issues: {result.get('created_issues')}")
        if result.get("sprint_assigned"):
            print(f"   ✅ Assigned to Sprint: {sprint_name}")
        else:
            print(f"   ⚠️ Sprint Assignment Skipped (Sprint might not exist)")
    else:
        print(f"❌ Sync Failed: {result}")

    # Verify fields of the first created issue
    if result.get("created_issues"):
        from tools.jira_tool import get_issue
        issue_key = result["created_issues"][0]
        print(f"\nVerifying fields for {issue_key}...")
        issue_details = get_issue(issue_key)
        print(f"Details: {json.dumps(issue_details, indent=2)}")
        
        # Note: get_issue might need update to return these new fields if we want to see them
        # But for now, let's see what it returns. It currently returns a fixed dict.
        # We should update get_issue to return more fields for verification.

if __name__ == "__main__":
    test_complex_sync()
