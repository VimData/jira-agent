import sys
import os
from dotenv import load_dotenv

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
load_dotenv()

from tools.jira_tool import create_issue, get_issue, update_issue, search_issues

def test_crud():
    print("Testing Jira CRUD Operations...")
    
    # 1. Create
    print("\n1. Creating Issue...")
    # Note: You might need to change 'PROJ' to a real project key in your Jira
    project_key = os.getenv("JIRA_PROJECT_KEY", "PROJ") 
    new_issue = create_issue(project_key, "Test Issue from Agent", "This is a test description.")
    
    if "error" in new_issue:
        print(f"❌ Create Failed: {new_issue['error']}")
        return
        
    key = new_issue["key"]
    print(f"✅ Created: {key}")
    
    # 2. Read
    print(f"\n2. Reading {key}...")
    issue = get_issue(key)
    if "error" in issue:
        print(f"❌ Read Failed: {issue['error']}")
    else:
        print(f"✅ Read: {issue['summary']} - Status: {issue['status']}")
        
    # 3. Update
    print(f"\n3. Updating {key}...")
    updated = update_issue(key, {"description": "Updated description by Agent."})
    if "error" in updated:
        print(f"❌ Update Failed: {updated['error']}")
    else:
        print(f"✅ Updated.")
        
    # 4. Search
    print(f"\n4. Searching...")
    results = search_issues(f"key = {key}")
    if results and "error" not in results[0]:
        print(f"✅ Found {len(results)} issue(s).")
    else:
        print(f"❌ Search Failed: {results}")

if __name__ == "__main__":
    test_crud()
