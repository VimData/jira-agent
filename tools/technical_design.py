"""
Technical Design Tools
"""
from typing import Dict

def create_technical_design(task: dict) -> dict:
    """
    Generates a technical design for a given task.
    """
    title = task.get("refined_title", task.get("title", "Unknown Task"))
    print(f"[Tool: create_technical_design] Creating technical design for: {title}")
    
    return {
        "task_title": title,
        "architecture": "Microservices",
        "components": ["API Gateway", "Auth Service", "Database"],
        "data_model": {
            "table": "users",
            "fields": ["id", "username", "password_hash"]
        },
        "api_endpoints": [
            "POST /api/v1/login",
            "POST /api/v1/register"
        ],
        "complexity_estimation": "Medium"
    }

def review_code_quality(code_snippet: str) -> dict:
    """
    Reviews a code snippet for quality standards.
    """
    print(f"[Tool: review_code_quality] Reviewing code quality...")
    
    issues = []
    if "print(" in code_snippet:
        issues.append("Avoid using print() in production code. Use logging.")
    
    if not issues:
        return {"status": "approved", "comments": "Code looks good."}
    else:
        return {"status": "needs_improvement", "issues": issues}
