import sys
import os
import time
from dotenv import load_dotenv

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
load_dotenv()

from tools.jira_tool import search_issues

def test_search_caching():
    print("Testing Search Caching...")
    
    jql = "project = EAG ORDER BY created DESC"
    
    # First call: Should hit API
    start_time = time.time()
    results1 = search_issues(jql, use_cache=True)
    duration1 = time.time() - start_time
    print(f"Call 1 (API): Found {len(results1)} issues in {duration1:.2f}s")
    
    # Second call: Should hit Cache (instant)
    start_time = time.time()
    results2 = search_issues(jql, use_cache=True)
    duration2 = time.time() - start_time
    print(f"Call 2 (Cache): Found {len(results2)} issues in {duration2:.2f}s")
    
    if duration2 < 0.1 and len(results1) == len(results2):
        print("✅ Caching works!")
    else:
        print("❌ Caching failed or API too fast?")

if __name__ == "__main__":
    test_search_caching()
