"""
Business Analysis Tools
"""
from typing import Dict

def analyze_task(task_description: str) -> dict:
    """
    Refines a raw task description into a structured requirement with acceptance criteria.
    """
    print(f"[Tool: analyze_task] Analyzing task: {task_description}")
    
    return {
        "original_task": task_description,
        "refined_title": f"Implement: {task_description}",
        "summary": f"As a user, I want to {task_description.lower()} so that I can achieve my goal.",
        "acceptance_criteria": [
            "Criteria 1: Feature must work as expected",
            "Criteria 2: Error handling must be present",
            "Criteria 3: UI must be responsive"
        ],
        "complexity_score": 3
    }

def conduct_walkthrough(task: dict) -> dict:
    """
    Conducts a business walkthrough of a task.
    """
    print(f"[Tool: conduct_walkthrough] Conducting walkthrough for: {task.get('refined_title', 'Unknown Task')}")
    
    if not task.get("acceptance_criteria"):
        return {
            "status": "rejected",
            "reason": "Missing acceptance criteria"
        }
        
    return {
        "status": "approved",
        "feedback": "Task is clear and meets business standards."
    }
