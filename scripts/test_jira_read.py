import sys
import os
from dotenv import load_dotenv

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
load_dotenv()

from tools.jira_tool import get_epics, get_sprints, get_project_users, search_issues

def test_read_operations():
    print("Testing Jira Read Operations...")
    
    project_key = os.getenv("JIRA_PROJECT", "EAG")
    print(f"Target Project: {project_key}")
    
    # 1. Get Epics
    print("\n1. Fetching Epics...")
    epics = get_epics(project_key)
    print(f"✅ Found {len(epics)} Epics.")
    if epics and "error" not in epics[0]:
        print(f"   Sample: {epics[0]['summary']}")
        
    # 2. Get Sprints
    print("\n2. Fetching Sprints...")
    sprints = get_sprints(project_key)
    print(f"✅ Found {len(sprints)} Sprints.")
    if sprints and "error" not in sprints[0]:
        print(f"   Sample: {sprints[0]['name']} ({sprints[0]['state']})")
    elif sprints and "error" in sprints[0]:
        print(f"   ⚠️ Sprint fetch warning: {sprints[0]['error']}")
        
    # 3. Get Users
    print("\n3. Fetching Users...")
    users = get_project_users(project_key)
    print(f"✅ Found {len(users)} Users.")
    if users and "error" not in users[0]:
        print(f"   Sample: {users[0]['name']}")

if __name__ == "__main__":
    test_read_operations()
