"""
Jira Interaction Tools (Real API)
"""
import os
import json
import pathlib
from typing import List, Dict, Optional
from jira import JIRA
from dotenv import load_dotenv

load_dotenv()

class JiraClient:
    _instance = None

    @classmethod
    def get_instance(cls):
        if cls._instance is None:
            url = os.getenv("JIRA_URL")
            email = os.getenv("JIRA_EMAIL")
            token = os.getenv("JIRA_API_TOKEN")
            
            if not all([url, email, token]):
                print("⚠️ Missing Jira credentials in .env. Using Mock Mode.")
                return None
                
            if not url.startswith("http"):
                url = f"https://{url}"
                
            try:
                cls._instance = JIRA(server=url, basic_auth=(email, token))
                # print(f"✅ Connected to Jira: {url}")
            except Exception as e:
                print(f"❌ Failed to connect to Jira: {e}")
                return None
        return cls._instance

# ==============================================================================
# CACHING HELPERS
# ==============================================================================

CACHE_DIR = pathlib.Path(__file__).parent.parent / "data"
CACHE_DIR.mkdir(exist_ok=True)

def _get_cache_path(key: str) -> pathlib.Path:
    return CACHE_DIR / f"{key}.json"

def _load_cache(key: str) -> Optional[List[Dict]]:
    path = _get_cache_path(key)
    if path.exists():
        try:
            # print(f"[Cache] Loading {key} from file.")
            return json.loads(path.read_text())
        except Exception as e:
            print(f"[Cache] Failed to load {key}: {e}")
            return None
    return None

def _save_cache(key: str, data: List[Dict]):
    try:
        path = _get_cache_path(key)
        path.write_text(json.dumps(data, indent=2))
        # print(f"[Cache] Saved {key} to file.")
    except Exception as e:
        print(f"[Cache] Failed to save {key}: {e}")

def _get_project_key(project_key: Optional[str]) -> str:
    if project_key:
        return project_key
    env_key = os.getenv("JIRA_PROJECT")
    if env_key:
        return env_key
    return "EAG" # Default fallback

# ==============================================================================
# READ TOOLS (Accessible by All Agents)
# ==============================================================================

def get_issue(issue_key: str) -> dict:
    """
    Retrieves details of a specific Jira issue.
    """
    jira = JiraClient.get_instance()
    if not jira:
        return {"error": "Jira not configured", "key": issue_key, "status": "Mock Status"}

    try:
        issue = jira.issue(issue_key)
        return {
            "key": issue.key,
            "summary": issue.fields.summary,
            "description": issue.fields.description,
            "status": issue.fields.status.name,
            "assignee": issue.fields.assignee.displayName if issue.fields.assignee else "Unassigned",
            "priority": issue.fields.priority.name if hasattr(issue.fields, 'priority') and issue.fields.priority else "None",
            "type": issue.fields.issuetype.name,
            "labels": issue.fields.labels,
            "estimate": issue.fields.timetracking.originalEstimate if hasattr(issue.fields, 'timetracking') and hasattr(issue.fields.timetracking, 'originalEstimate') else "None"
        }
    except Exception as e:
        return {"error": str(e)}

def search_issues(jql: str, use_cache: bool = False) -> list:
    """
    Searches for issues using JQL. Useful for finding previous stories, bugs, etc.
    """
    if use_cache:
        # Simple cache key based on JQL hash or string
        import hashlib
        jql_hash = hashlib.md5(jql.encode()).hexdigest()
        cache_key = f"search_{jql_hash}"
        cached = _load_cache(cache_key)
        if cached:
            return cached

    jira = JiraClient.get_instance()
    if not jira:
        return [{"key": "MOCK-1", "summary": "Mock Issue"}]

    try:
        issues = jira.search_issues(jql, maxResults=20)
        data = [{
            "key": issue.key,
            "summary": issue.fields.summary,
            "status": issue.fields.status.name,
            "type": issue.fields.issuetype.name
        } for issue in issues]
        
        if use_cache:
            _save_cache(cache_key, data)
            
        return data
    except Exception as e:
        return [{"error": str(e)}]

def get_epics(project_key: Optional[str] = None) -> list:
    """
    Fetches all Epics for a given project. Uses cache if available.
    """
    project_key = _get_project_key(project_key)
    cache_key = f"epics_{project_key}"
    
    cached = _load_cache(cache_key)
    if cached:
        return cached
        
    epics = search_issues(f"project = {project_key} AND issuetype = Epic")
    if epics and "error" not in epics[0]:
        _save_cache(cache_key, epics)
    return epics

def get_project_users(project_key: Optional[str] = None) -> list:
    """
    Fetches assignable users for a project. Uses cache if available.
    """
    project_key = _get_project_key(project_key)
    cache_key = f"users_{project_key}"
    
    cached = _load_cache(cache_key)
    if cached:
        return cached

    jira = JiraClient.get_instance()
    if not jira:
        return [
            {"name": "Sanskriti Pandey", "accountId": "mock-sanskriti", "email": "sanskriti@example.com"},
            {"name": "Suhasini Chundari", "accountId": "mock-suhasini", "email": "suhasini@example.com"},
            {"name": "Shubham Rawat", "accountId": "mock-shubham", "email": "shubham@example.com"}
        ]
        
    try:
        users = jira.search_assignable_users_for_projects(username="", projectKeys=project_key)
        data = [{"name": u.displayName, "accountId": u.accountId, "email": u.emailAddress} for u in users]
        _save_cache(cache_key, data)
        return data
    except Exception as e:
        return [{"error": str(e)}]

def get_sprints(project_key: Optional[str] = None) -> list:
    """
    Fetches sprints for a project. Uses cache if available.
    """
    project_key = _get_project_key(project_key)
    cache_key = f"sprints_{project_key}"
    
    cached = _load_cache(cache_key)
    if cached:
        return cached

    jira = JiraClient.get_instance()
    if not jira:
        return [{"name": "Mock Sprint 1", "state": "active"}]
        
    try:
        # 1. Find board for project
        boards = jira.boards(name=project_key)
        if not boards:
            # Try searching by project key in name
            boards = jira.boards(name=project_key)
            
        if not boards:
             # Fallback: try finding any board that contains this project
             # This is tricky in simple API, so we might just return "Board not found"
             return [{"error": f"No board found with name {project_key}. Cannot list sprints directly."}]
            
        board_id = boards[0].id
        sprints = jira.sprints(board_id)
        data = [{"id": s.id, "name": s.name, "state": s.state} for s in sprints]
        _save_cache(cache_key, data)
        return data
    except Exception as e:
        return [{"error": str(e)}]

# ==============================================================================
# WRITE TOOLS (Restricted to Project Manager / Scrum Master)
# ==============================================================================

from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type
from jira.exceptions import JIRAError

def _is_rate_limit_error(exception):
    """Return True if the exception is a rate limit error (429)."""
    return isinstance(exception, JIRAError) and exception.status_code == 429

@retry(
    retry=retry_if_exception_type(JIRAError),
    wait=wait_exponential(multiplier=2, min=2, max=20), # Wait 2s, 4s, 8s...
    stop=stop_after_attempt(5),
    reraise=True
)
def _bulk_create_issues_safe(jira, issues_payload: List[Dict]) -> List:
    """
    Wrapper for bulk creation with retry logic for rate limits.
    """
    return jira.create_issues(field_list=issues_payload)

def sync_sprint_to_jira(project_key: str, sprint_name: str, tasks_json: str) -> dict:
    """
    Batch creates/updates a list of tasks in Jira using BULK API.
    
    Args:
        project_key: The Jira project key (e.g., 'PROJ').
        sprint_name: The name of the sprint.
        tasks_json: A JSON string representing a list of tasks.
    """
    try:
        tasks = json.loads(tasks_json)
    except json.JSONDecodeError:
        return {"error": "Invalid JSON format for tasks_json"}
        
    jira = JiraClient.get_instance()
    if not jira:
        print(f"[Mock] Batch Syncing {len(tasks)} tasks to {project_key} for sprint {sprint_name}")
        return {"status": "success", "created_count": len(tasks), "mode": "mock"}

    print(f"🚀 Starting Bulk Sync for Sprint: {sprint_name} ({len(tasks)} tasks)")
    
    # Prepare payload for bulk creation
    issues_payload = []
    
    for i, task in enumerate(tasks):
        summary = task.get("summary")
        description = task.get("description", "")
        issuetype = task.get("type", "Task")
        assignee_id = task.get("assignee_id")
        parent_key = task.get("parent_key")
        priority = task.get("priority") # e.g., "High", "Medium"
        labels = task.get("labels", []) # List of strings
        estimate = task.get("estimate") # e.g., "2d", "4h"
        
        fields = {
            'project': {'key': project_key},
            'summary': summary,
            'description': description,
            'issuetype': {'name': issuetype},
        }
        if assignee_id:
            fields['assignee'] = {'accountId': assignee_id}
        if parent_key:
            fields['parent'] = {'key': parent_key}
        if priority:
            fields['priority'] = {'name': priority}
        if labels:
            fields['labels'] = labels
        if estimate:
            fields['timetracking'] = {'originalEstimate': estimate}
            
        issues_payload.append(fields)

    if not issues_payload:
        return {"status": "completed", "created_count": 0}

    try:
        # Perform bulk creation with retry
        results = _bulk_create_issues_safe(jira, issues_payload)
        
        created_keys = []
        
        for result in results:
            if isinstance(result, dict) and 'issue' in result:
                issue = result['issue']
                created_keys.append(issue.key)
                print(f"✅ Created {issue.key}")
            elif result and hasattr(result, 'key'):
                created_keys.append(result.key)
                print(f"✅ Created {result.key}")
            elif isinstance(result, dict) and 'key' in result:
                created_keys.append(result['key'])
                print(f"✅ Created {result['key']}")
            else:
                print(f"⚠️ Unknown result format: {result}")

        # Assign to Sprint if sprint_name is provided and issues were created
        sprint_assigned = False
        if sprint_name and created_keys:
            try:
                # 1. Find board (reusing logic from get_sprints)
                boards = jira.boards(name=project_key)
                if not boards:
                    boards = jira.boards(name=project_key)
                
                if boards:
                    board_id = boards[0].id
                    # 2. Find sprint by name
                    sprints = jira.sprints(board_id)
                    target_sprint = next((s for s in sprints if s.name == sprint_name), None)
                    
                    if target_sprint:
                        jira.add_issues_to_sprint(target_sprint.id, created_keys)
                        print(f"✅ Added {len(created_keys)} issues to Sprint: {sprint_name}")
                        sprint_assigned = True
                    else:
                        print(f"⚠️ Sprint '{sprint_name}' not found on board {board_id}. Issues created but not assigned to sprint.")
                else:
                    print(f"⚠️ No board found for project {project_key}. Cannot assign to sprint.")
            except Exception as e:
                print(f"❌ Failed to assign to sprint: {e}")

        return {
            "status": "completed",
            "project": project_key,
            "sprint": sprint_name,
            "sprint_assigned": sprint_assigned,
            "created_issues": created_keys,
            "count": len(created_keys)
        }

    except Exception as e:
        print(f"❌ Bulk Create Failed: {e}")
        return {
            "status": "failed",
            "error": str(e),
            "project": project_key
        }
