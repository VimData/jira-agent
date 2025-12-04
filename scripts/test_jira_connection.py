import sys
import os
from dotenv import load_dotenv

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
load_dotenv()

from tools.jira_tool import JiraClient

def test_connection():
    print("Testing Jira Connection...")
    
    url = os.getenv("JIRA_URL")
    email = os.getenv("JIRA_EMAIL")
    token = os.getenv("JIRA_API_TOKEN")
    
    print(f"URL: {url}")
    print(f"Email: {email}")
    print(f"Token: {'*' * 5 if token else 'None'}")

    client = JiraClient.get_instance()
    if client:
        print("✅ Connection Successful!")
        try:
            user = client.myself()
            print(f"Authenticated as: {user['displayName']} ({user['emailAddress']})")
        except Exception as e:
            print(f"⚠️ Connected but failed to fetch user info: {e}")
    else:
        print("❌ Connection Failed. Check .env credentials.")

if __name__ == "__main__":
    test_connection()
