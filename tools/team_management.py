"""
Team Management Tools
"""
from typing import Dict, List

def check_team_capacity(developers: list[dict]) -> dict:
    """
    Analyzes the current capacity of the team.
    """
    print(f"[Tool: check_team_capacity] Checking team capacity...")
    
    total_capacity = 0
    available_capacity = 0
    
    for dev in developers:
        total_capacity += dev.get("total_capacity", 0)
        available_capacity += dev.get("available_capacity", 0)
        
    return {
        "total_capacity": total_capacity,
        "available_capacity": available_capacity,
        "utilization": f"{((total_capacity - available_capacity) / total_capacity * 100):.1f}%" if total_capacity > 0 else "0%"
    }

def assign_task(task: dict, developers: list[dict]) -> dict:
    """
    Assigns a task to the most suitable developer.
    """
    task_title = task.get("refined_title", task.get("title", "Unknown Task"))
    complexity = task.get("complexity_score", 1)
    
    print(f"[Tool: assign_task] Assigning task: {task_title} (Complexity: {complexity})")
    
    selected_dev = None
    for dev in developers:
        if dev.get("available_capacity", 0) >= complexity:
            selected_dev = dev
            break
    
    if selected_dev:
        selected_dev["available_capacity"] -= complexity
        return {
            "status": "assigned",
            "assigned_to": selected_dev["name"],
            "remaining_capacity": selected_dev["available_capacity"]
        }
    else:
        return {
            "status": "unassigned",
            "reason": "Insufficient capacity"
        }
