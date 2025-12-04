import os
import requests
from requests.auth import HTTPBasicAuth
from dotenv import load_dotenv

load_dotenv()

def test_raw_connection():
    token = os.getenv("JIRA_API_TOKEN", "").strip()
    email = os.getenv("JIRA_EMAIL", "").strip()
    url = os.getenv("JIRA_URL", "").strip()

    print(f"URL: '{url}'")
    print(f"Email: '{email}'")
    print(f"Token Length: {len(token)}")
    print(f"Token Start: {token[:5]}...")
    print(f"Token End: ...{token[-5:]}")
    
    # Check for common copy-paste issues
    if " " in token:
        print("⚠️ WARNING: Token contains spaces!")
    if "\\n" in token:
        print("⚠️ WARNING: Token contains newlines!")

    if not url or not email or not token:
        print("❌ Missing credentials.")
        return

    # Ensure URL format
    if not url.startswith("http"):
        url = f"https://{url}"
    
    api_endpoint = f"{url}/rest/api/3/myself"
    
    print(f"Testing GET {api_endpoint}...")

    try:
        response = requests.get(
            api_endpoint,
            auth=HTTPBasicAuth(email, token),
            headers={"Accept": "application/json"}
        )
        
        print(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            print("✅ Success!")
            print(response.json().get("displayName"))
        else:
            print(f"❌ Failed: {response.text}")
            
    except Exception as e:
        print(f"❌ Exception: {e}")

if __name__ == "__main__":
    test_raw_connection()
