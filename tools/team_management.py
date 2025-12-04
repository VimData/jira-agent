"""
Team Management Tools
"""
import json
import pathlib

def load_developers() -> list[dict]:
    try:
        dev_file = pathlib.Path(__file__).parent.parent / "developers.json"
        if dev_file.exists():
            return json.loads(dev_file.read_text())
    except Exception as e:
        print(f"Error loading developers.json: {e}")
    return []

def check_team_capacity() -> dict:
    """
    Analyzes the current capacity of the team.
    """
    print(f"[Tool: check_team_capacity] Checking team capacity...")
    developers = load_developers()
    
    # Mock capacity for now since we don't persist state
    total_capacity = len(developers) * 5 # 5 points per dev
    available_capacity = len(developers) * 3 # Mock 3 points available
    
    return {
        "total_capacity": total_capacity,
        "available_capacity": available_capacity,
        "utilization": "40%"
    }

def assign_task(task_title: str, assignee_name: str, complexity: int = 1) -> dict:
    """
    Assigns a task to a specific developer.
    """
    print(f"[Tool: assign_task] Assigning '{task_title}' to {assignee_name} (Complexity: {complexity})")
    
    # In a real app, we would update the developer's capacity in a DB/file.
    # For now, we just acknowledge the assignment.
    
    return {
        "status": "assigned",
        "assigned_to": assignee_name,
        "task": task_title,
        "complexity": complexity
    }
