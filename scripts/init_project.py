#!/usr/bin/env python3
"""Initialize a new ADK agent project with standard structure."""

import os
import sys
from pathlib import Path

def create_directory_structure():
    """Create standard project directories."""
    dirs = [
        "agents",
        "tools",
        "core",
        "tests",
        "scripts",
        "docs"
    ]
    
    for dir_name in dirs:
        Path(dir_name).mkdir(exist_ok=True)
        (Path(dir_name) / "__init__.py").touch()
    
    print("✓ Directory structure created")

def create_pyproject_toml():
    """Create pyproject.toml for uv."""
    content = '''[project]
name = "jira-agent"
version = "0.1.0"
description = "Jira Agent with MCP Server"
requires-python = ">=3.10"

dependencies = [
    "google-adk>=1.17.0",
    "python-dotenv>=1.0.0",
    "pydantic>=2.0.0",
    "pydantic-settings>=2.0.0",
    "structlog>=24.1.0",
    "fastapi>=0.109.0",
    "uvicorn>=0.27.0",
]

[project.optional-dependencies]
dev = [
    "pytest>=7.4.0",
    "pytest-asyncio>=0.21.0",
    "black>=23.7.0",
    "ruff>=0.0.292",
]

[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[tool.black]
line-length = 100
'''
    Path("pyproject.toml").write_text(content)
    print("✓ pyproject.toml created")

def create_env_template():
    """Create .env.example template."""
    content = '''# Google API Configuration
GOOGLE_API_KEY=your_api_key_here
GOOGLE_GENAI_USE_VERTEXAI=false
GOOGLE_CLOUD_PROJECT=your-project-id
GOOGLE_CLOUD_LOCATION=us-central1

# Logging
LOG_LEVEL=INFO
LOG_FORMAT=json

# Agent Configuration
AGENT_NAME=root_agent
MODEL_NAME=gemini-2.5-flash
THINKING_BUDGET=512
'''
    Path(".env.example").write_text(content)
    print("✓ .env.example created")

def create_gitignore():
    """Create .gitignore file."""
    content = '''.env
.venv/
__pycache__/
*.pyc
.pytest_cache/
.coverage
.ruff_cache/
.DS_Store
*.egg-info/
dist/
build/
.idea/
.vscode/
uv.lock
'''
    Path(".gitignore").write_text(content)
    print("✓ .gitignore created")

if __name__ == "__main__":
    create_directory_structure()
    create_pyproject_toml()
    create_env_template()
    create_gitignore()
    print("\n✅ Project initialized! Next steps:")
    print("   1. uv venv")
    print("   2. source .venv/bin/activate")
    print("   3. uv sync")
