"""
Jira Tool for interacting with Jira (Mocked).
"""
from typing import Dict, List, Optional
import random

def get_issue(issue_key: str) -> dict:
    """
    Retrieves details of a specific Jira issue.
    """
    print(f"[Tool: get_issue] Fetching issue: {issue_key}")
    
    # Mock response
    return {
        "key": issue_key,
        "summary": f"Summary for {issue_key}",
        "description": f"Detailed description for {issue_key}. As a user...",
        "status": "To Do",
        "assignee": "Unassigned",
        "priority": "Medium",
        "comments": [
            {"author": "Alice", "body": "Looking into this."},
            {"author": "Bob", "body": "Needs more requirements."}
        ]
    }

def search_issues(jql: str) -> list[dict]:
    """
    Searches for Jira issues using JQL (Jira Query Language).
    """
    print(f"[Tool: search_issues] Searching with JQL: {jql}")
    
    # Mock response
    return [
        {"key": "PROJ-101", "summary": "Login page implementation", "status": "In Progress"},
        {"key": "PROJ-102", "summary": "Database schema design", "status": "Done"},
        {"key": "PROJ-103", "summary": "API authentication", "status": "To Do"}
    ]

def create_issue(project: str, summary: str, description: str, issuetype: str = "Task") -> dict:
    """
    Creates a new Jira issue.
    """
    print(f"[Tool: create_issue] Creating {issuetype} in {project}: {summary}")
    
    new_key = f"{project}-{random.randint(1000, 9999)}"
    return {
        "key": new_key,
        "self": f"https://jira.example.com/rest/api/2/issue/{new_key}",
        "status": "success"
    }

def update_issue(issue_key: str, fields: dict) -> dict:
    """
    Updates an existing Jira issue.
    """
    print(f"[Tool: update_issue] Updating {issue_key} with {fields}")
    
    return {
        "key": issue_key,
        "status": "updated"
    }
