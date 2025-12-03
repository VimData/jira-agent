"""
Project Management Tools
"""
from typing import Dict, List
from datetime import datetime

def create_sprint_plan(requirements: str) -> dict:
    """
    Creates a high-level sprint plan based on the provided requirements.
    """
    print(f"[Tool: create_sprint_plan] Analyzing requirements: {requirements}")
    
    plan = {
        "sprint_id": f"SPRINT-{datetime.now().strftime('%Y%m%d')}",
        "goal": "Implement core features based on requirements",
        "tasks": [
            {"id": 1, "title": "Analyze Requirements", "status": "Pending"},
            {"id": 2, "title": "Design Architecture", "status": "Pending"},
            {"id": 3, "title": "Implementation", "status": "Pending"}
        ],
        "created_at": datetime.now().isoformat()
    }
    return plan

def sync_jira_sprint(sprint_id: str, sprint_plan: dict) -> dict:
    """
    Syncs the current plan with Jira (Mocked).
    """
    if not sprint_plan:
        return {"error": "No active sprint plan to sync"}
        
    print(f"[Tool: sync_jira_sprint] Syncing sprint {sprint_id} to Jira...")
    
    return {
        "status": "success",
        "jira_sprint_id": 101,
        "synced_tasks": len(sprint_plan.get("tasks", [])),
        "message": f"Sprint {sprint_id} synced successfully to Jira"
    }
