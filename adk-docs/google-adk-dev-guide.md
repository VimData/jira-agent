# Google ADK Developer Guide
## Building Production-Ready Agents with Python

> A comprehensive guide for developers to create, deploy, and manage Google ADK-based agents with best practices for logging, modularity, and maintainability.

**Target Audience:** Software developers, AI engineers, and technical agents  
**Framework:** Google Agent Development Kit (ADK) v1.19.0+  
**Python Version:** 3.10+  
**Package Manager:** `uv` (for all dependency management)

---

## Table of Contents

1. [Quick Start](#quick-start)
2. [Project Structure & Setup](#project-structure--setup)
3. [Core Concepts](#core-concepts)
4. [Agent Implementation](#agent-implementation)
5. [Tool Development](#tool-development)
6. [Logging & Debugging](#logging--debugging)
7. [Modularity Patterns](#modularity-patterns)
8. [Multi-Agent Systems](#multi-agent-systems)
9. [Deployment Guide](#deployment-guide)
10. [Testing & Evaluation](#testing--evaluation)
11. [Troubleshooting](#troubleshooting)

---

## Quick Start

### Prerequisites

- Python 3.10 or higher
- `uv` package manager installed ([Installation Guide](https://github.com/astral-sh/uv))
- Google Cloud Project with ADK enabled
- Gemini API key or Vertex AI credentials

### 5-Minute Setup

```bash
# Create project directory
mkdir my-adk-agent && cd my-adk-agent

# Initialize uv project with Python 3.12
uv init --python 3.12

# Create virtual environment
uv venv

# Activate virtual environment
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install Google ADK and dependencies
uv pip install google-adk python-dotenv

# Create .env file
cat > .env << 'EOF'
GOOGLE_API_KEY=your_api_key_here
GOOGLE_GENAI_USE_VERTEXAI=false
GOOGLE_CLOUD_PROJECT=your-project-id
GOOGLE_CLOUD_LOCATION=us-central1
EOF

# Verify installation
python -c "from google.adk.agents import Agent; print('âœ“ ADK installed successfully')"
```

### Your First Agent (< 30 lines)

```python
# agent.py
from google.adk.agents import Agent
from dotenv import load_dotenv

load_dotenv()

# Define a simple tool
def get_current_time(city: str) -> dict:
    """Returns the current time in a city (mock implementation)."""
    times = {"new york": "10:30 AM", "london": "3:30 PM", "tokyo": "7:30 PM"}
    return {
        "status": "success",
        "city": city,
        "time": times.get(city.lower(), "Unknown")
    }

# Create agent
root_agent = Agent(
    name='time_assistant',
    model='gemini-2.0-flash',
    description='Tells you the current time in any city.',
    instruction='You are a helpful assistant. Use the get_current_time tool to answer time queries.',
    tools=[get_current_time]
)
```

Run locally:
```bash
adk web
# Visit http://localhost:8000
```

---

## Project Structure & Setup

### Recommended Directory Layout

```
my-adk-project/
â”œâ”€â”€ .env                          # Environment variables (gitignore this)
â”œâ”€â”€ .env.example                  # Template for .env
â”œâ”€â”€ .gitignore
â”œâ”€â”€ pyproject.toml               # uv project config
â”œâ”€â”€ uv.lock                       # Locked dependencies
â”œâ”€â”€ README.md
â”œâ”€â”€ agents/
â”‚   â”œâ”€â”€ __init__.py
â”‚   â”œâ”€â”€ root_agent.py            # Main orchestrator agent
â”‚   â”œâ”€â”€ specialized_agent_1.py    # Domain-specific agent
â”‚   â””â”€â”€ specialized_agent_2.py
â”œâ”€â”€ tools/
â”‚   â”œâ”€â”€ __init__.py
â”‚   â”œâ”€â”€ base.py                  # Base tool classes
â”‚   â”œâ”€â”€ db_tools.py              # Database operations
â”‚   â”œâ”€â”€ api_tools.py             # External API integrations
â”‚   â””â”€â”€ utils.py
â”œâ”€â”€ core/
â”‚   â”œâ”€â”€ __init__.py
â”‚   â”œâ”€â”€ logger.py                # Centralized logging setup
â”‚   â”œâ”€â”€ config.py                # Configuration management
â”‚   â”œâ”€â”€ session.py               # Session handling
â”‚   â””â”€â”€ runner.py                # Custom runner implementations
â”œâ”€â”€ tests/
â”‚   â”œâ”€â”€ __init__.py
â”‚   â”œâ”€â”€ test_agents.py
â”‚   â”œâ”€â”€ test_tools.py
â”‚   â””â”€â”€ fixtures/
â”œâ”€â”€ scripts/
â”‚   â”œâ”€â”€ run_local.py            # Local development runner
â”‚   â”œâ”€â”€ deploy.py               # Deployment script
â”‚   â””â”€â”€ migrate_data.py
â””â”€â”€ docs/
    â”œâ”€â”€ ARCHITECTURE.md
    â””â”€â”€ API_REFERENCE.md
```

### Setup with uv

#### 1. Initialize Project

```bash
# Create new project with specific Python version
uv init --python 3.12 my-adk-project
cd my-adk-project

# Or set Python for existing project
uv python install 3.12
uv venv --python 3.12
```

#### 2. Configure pyproject.toml

```toml
[project]
name = "my-adk-project"
version = "0.1.0"
description = "Production-ready ADK agent system"
requires-python = ">=3.10"

dependencies = [
    "google-adk>=1.17.0",
    "python-dotenv>=1.0.0",
    "pydantic>=2.0.0",
    "pydantic-settings>=2.0.0",
    "structlog>=24.1.0",
    "google-cloud-logging>=3.5.0",
]

[project.optional-dependencies]
dev = [
    "pytest>=7.4.0",
    "pytest-asyncio>=0.21.0",
    "pytest-cov>=4.1.0",
    "black>=23.7.0",
    "ruff>=0.0.292",
    "mypy>=1.5.0",
]
deploy = [
    "google-cloud-run>=1.0.0",
    "google-cloud-build>=3.15.0",
]

[tool.uv]
dev-dependencies = [
    "pytest",
    "pytest-asyncio",
    "black",
    "ruff",
]

[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[tool.black]
line-length = 100

[tool.ruff]
line-length = 100
target-version = "py310"
```

#### 3. Install Dependencies

```bash
# Install all dependencies
uv sync

# Install with dev dependencies
uv sync --extra dev

# Add new dependency
uv pip install requests

# Update specific package
uv pip install --upgrade google-adk

# Install from git
uv pip install git+https://github.com/google/adk-python.git@main
```

#### 4. Virtual Environment Management

```bash
# Create venv
uv venv .venv --python 3.12

# Activate
source .venv/bin/activate

# Use in script without activation
uv run python my_script.py

# Run with specific environment
uv run --python 3.12 my_script.py
```

#### 5. Lock Dependencies for Reproducibility

```bash
# Create uv.lock (automatically created by uv sync)
uv sync

# Freeze current environment
uv pip freeze > requirements-frozen.txt

# Use in CI/CD
uv sync --frozen  # Fails if lock file is stale
```

### Environment Configuration

Create `.env.example`:
```
# API Configuration
GOOGLE_API_KEY=your_api_key_here
GOOGLE_GENAI_USE_VERTEXAI=false

# Vertex AI Configuration (if using)
GOOGLE_CLOUD_PROJECT=your-project-id
GOOGLE_CLOUD_LOCATION=us-central1

# Logging
LOG_LEVEL=INFO
LOG_FORMAT=json

# Agent Configuration
AGENT_NAME=production_agent
MODEL_NAME=gemini-2.5-flash
THINKING_BUDGET=512

# Tool Configuration
DB_CONNECTION_STRING=
API_BASE_URL=
TIMEOUT_SECONDS=30
```

Create config management:
```python
# core/config.py
from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    # API Config
    google_api_key: str
    google_genai_use_vertexai: bool = False
    google_cloud_project: Optional[str] = None
    google_cloud_location: Optional[str] = "us-central1"
    
    # Logging
    log_level: str = "INFO"
    log_format: str = "json"
    
    # Agent Config
    agent_name: str = "root_agent"
    model_name: str = "gemini-2.5-flash"
    thinking_budget: int = 512
    
    # Tool Config
    timeout_seconds: int = 30
    
    class Config:
        env_file = ".env"

settings = Settings()
```

---

## Core Concepts

### Agent Types

#### 1. LLM Agent (Dynamic Reasoning)
Uses an LLM to dynamically decide actions based on instructions and context.

```python
from google.adk.agents import LlmAgent

agent = LlmAgent(
    name="intelligent_router",
    model="gemini-2.5-pro-preview",
    description="Routes queries to appropriate handlers",
    instruction="Analyze the user query and determine the best action.",
    tools=[tool1, tool2, tool3]
)
```

**Best for:** Complex decision-making, natural language understanding, dynamic workflows

#### 2. Workflow Agent (Deterministic Execution)
Follows predefined execution patterns (Sequential, Parallel, Loop).

```python
from google.adk.agents import SequentialAgent

sequential_workflow = SequentialAgent(
    name="data_pipeline",
    steps=[fetch_data_agent, transform_agent, validate_agent, save_agent]
)
```

**Best for:** Pipelines, data processing, repeatable workflows

#### 3. Multi-Agent System (Orchestration)
Multiple specialized agents coordinated by a parent agent.

```python
from google.adk.agents import LlmAgent

coordinator = LlmAgent(
    name="coordinator",
    model="gemini-2.5-flash",
    sub_agents=[researcher_agent, writer_agent, editor_agent]
)
```

**Best for:** Complex problems requiring specialization, scaling reasoning

---

## Agent Implementation

### Basic Agent Setup

```python
# agents/base.py - Reusable agent factory
import logging
from google.adk.agents import LlmAgent
from google.genai import types
from core.config import settings

logger = logging.getLogger(__name__)

class AgentFactory:
    """Factory for creating consistently configured agents."""
    
    @staticmethod
    def create_agent(
        name: str,
        description: str,
        instruction: str,
        tools: list = None,
        model: str = None,
        temperature: float = 0.7,
        max_tokens: int = 2048
    ) -> LlmAgent:
        """
        Create a configured LLM agent with best practices.
        
        Args:
            name: Unique agent identifier
            description: Brief description for multi-agent routing
            instruction: Detailed behavior instructions
            tools: List of tools available to agent
            model: LLM model name
            temperature: LLM temperature (0.0 = deterministic, 1.0 = random)
            max_tokens: Maximum output tokens
        
        Returns:
            Configured LlmAgent instance
        """
        if model is None:
            model = settings.model_name
        
        # Generate content config for fine-tuned LLM behavior
        generate_config = types.GenerateContentConfig(
            temperature=temperature,
            max_output_tokens=max_tokens,
            top_p=0.95,
            safety_settings=[
                types.SafetySetting(
                    category=types.HarmCategory.HARM_CATEGORY_DANGEROUS_CONTENT,
                    threshold=types.HarmBlockThreshold.BLOCK_MEDIUM_AND_ABOVE,
                )
            ]
        )
        
        logger.info(
            "Creating agent",
            extra={
                "agent_name": name,
                "model": model,
                "tools_count": len(tools or [])
            }
        )
        
        return LlmAgent(
            name=name,
            model=model,
            description=description,
            instruction=instruction,
            tools=tools or [],
            generate_content_config=generate_config
        )
```

### Agent with Structured I/O

```python
# agents/structured_agent.py
from pydantic import BaseModel, Field
from google.adk.agents import LlmAgent
import json

class UserQuery(BaseModel):
    """Input schema for agent."""
    query: str = Field(..., description="User's question or request")
    context: str = Field(default="", description="Optional context")

class AgentResponse(BaseModel):
    """Output schema for agent."""
    answer: str = Field(..., description="Agent's response")
    sources: list[str] = Field(default_factory=list, description="Information sources")
    confidence: float = Field(..., description="Response confidence 0-1")

def create_structured_agent() -> LlmAgent:
    """Create agent with input/output schemas."""
    return LlmAgent(
        name="structured_qa_agent",
        model="gemini-2.5-flash",
        description="Answers questions with structured output",
        instruction="""You are a helpful Q&A agent. Respond to user queries with structured JSON output.
        
For each query:
1. Analyze the question carefully
2. Provide a clear, concise answer
3. List sources if known
4. Rate your confidence in the response

Always respond with valid JSON matching the output schema.""",
        input_schema=UserQuery,
        output_schema=AgentResponse,
        output_key="qa_response"
    )
```

### Advanced: Agent with Thinking

```python
# agents/reasoning_agent.py
from google.adk.agents import LlmAgent
from google.adk.planners import BuiltInPlanner
from google.genai import types

def create_reasoning_agent() -> LlmAgent:
    """Create agent with extended reasoning capability."""
    
    thinking_config = types.ThinkingConfig(
        include_thoughts=True,
        thinking_budget=settings.thinking_budget
    )
    
    planner = BuiltInPlanner(thinking_config=thinking_config)
    
    return LlmAgent(
        name="reasoning_agent",
        model="gemini-2.5-pro-preview",  # Best for reasoning
        description="Solves complex problems through structured reasoning",
        instruction="""You are a logical reasoning agent. 
        
Before answering:
1. Think through the problem step-by-step
2. Consider edge cases and assumptions
3. Validate your reasoning
4. Provide clear explanations

Use your thinking capability to explore the problem space thoroughly.""",
        planner=planner,
        tools=[search_tool, calculation_tool]
    )
```

---

## Tool Development

### Tool Design Principles

1. **Single Responsibility:** Each tool does one thing well
2. **Explicit Error Handling:** Return structured errors
3. **Logging:** Log all invocations and results
4. **Type Hints:** Use Python type hints for clarity
5. **Idempotency:** Tools should be safe to retry
6. **Rate Limiting:** Implement if calling external APIs

### Base Tool Class

```python
# tools/base.py
import logging
from abc import ABC, abstractmethod
from typing import Any, Dict
from datetime import datetime
from functools import wraps

logger = logging.getLogger(__name__)

def log_tool_execution(func):
    """Decorator to log tool execution with timing."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        start_time = datetime.now()
        logger.info(f"Tool '{func.__name__}' invoked", extra={"args": str(args)[:100]})
        
        try:
            result = func(*args, **kwargs)
            duration = (datetime.now() - start_time).total_seconds()
            logger.info(
                f"Tool '{func.__name__}' completed successfully",
                extra={
                    "duration_seconds": duration,
                    "result_type": type(result).__name__
                }
            )
            return result
        except Exception as e:
            duration = (datetime.now() - start_time).total_seconds()
            logger.error(
                f"Tool '{func.__name__}' failed",
                extra={
                    "error": str(e),
                    "duration_seconds": duration,
                    "error_type": type(e).__name__
                }
            )
            raise
    
    return wrapper

class BaseTool(ABC):
    """Base class for all tools with built-in logging."""
    
    def __init__(self, name: str, description: str):
        self.name = name
        self.description = description
        self.logger = logging.getLogger(f"tool.{name}")
    
    @abstractmethod
    def execute(self, **kwargs) -> Dict[str, Any]:
        """Execute the tool. Must return structured dict."""
        pass
    
    def validate_inputs(self, **kwargs) -> bool:
        """Override to add input validation."""
        return True
```

### Function-Based Tools (Simpler)

```python
# tools/api_tools.py
import logging
from datetime import datetime
import requests
from core.config import settings

logger = logging.getLogger(__name__)

def search_web(query: str, num_results: int = 5) -> dict:
    """
    Search the web and return results.
    
    Args:
        query: Search query string
        num_results: Number of results to return
    
    Returns:
        dict with status and results or error
    """
    logger.info(f"Web search initiated", extra={
        "query": query[:100],
        "num_results": num_results
    })
    
    try:
        # Mock implementation - replace with real API
        results = [{
            "title": f"Result {i+1} for '{query}'",
            "url": f"https://example.com/{i}",
            "snippet": f"This is result number {i+1}"
        } for i in range(num_results)]
        
        logger.info("Web search completed", extra={
            "query": query[:100],
            "results_count": len(results)
        })
        
        return {
            "status": "success",
            "results": results,
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        logger.error(f"Web search failed: {str(e)}", extra={
            "query": query[:100],
            "error_type": type(e).__name__
        })
        return {
            "status": "error",
            "error": str(e),
            "query": query
        }

def get_weather(city: str) -> dict:
    """Get current weather for a city."""
    logger.info(f"Weather lookup", extra={"city": city})
    
    try:
        # Mock implementation
        weather_data = {
            "temperature": 72,
            "condition": "Sunny",
            "humidity": 65
        }
        logger.info("Weather lookup completed", extra={"city": city})
        return {
            "status": "success",
            "city": city,
            "weather": weather_data
        }
    except Exception as e:
        logger.error(f"Weather lookup failed for {city}: {str(e)}")
        return {
            "status": "error",
            "city": city,
            "error": str(e)
        }
```

### Class-Based Tools (Complex Logic)

```python
# tools/database_tools.py
import logging
from typing import Optional, List, Dict, Any
from datetime import datetime
from abc import abstractmethod
from tools.base import BaseTool

logger = logging.getLogger(__name__)

class DatabaseTool(BaseTool):
    """Base class for database operations."""
    
    def __init__(self, name: str, description: str, db_connection_string: str):
        super().__init__(name, description)
        self.connection_string = db_connection_string
        self.connection = None
    
    def connect(self):
        """Establish database connection."""
        self.logger.info("Connecting to database", extra={"db": self.connection_string[:50]})
        # Implementation specific to database type
    
    def disconnect(self):
        """Close database connection."""
        self.logger.info("Disconnecting from database")
        if self.connection:
            self.connection.close()

class QueryTool(DatabaseTool):
    """Execute database queries safely."""
    
    def execute(self, query: str, params: Optional[List] = None) -> Dict[str, Any]:
        """
        Execute a database query with logging and error handling.
        
        Args:
            query: SQL query string
            params: Query parameters for parameterized queries
        
        Returns:
            dict with query results or error information
        """
        if not self.validate_inputs(query=query):
            return {"status": "error", "error": "Invalid query parameters"}
        
        start_time = datetime.now()
        self.logger.info("Query execution started", extra={
            "query": query[:100],
            "has_params": params is not None
        })
        
        try:
            self.connect()
            cursor = self.connection.cursor()
            cursor.execute(query, params or ())
            results = cursor.fetchall()
            duration = (datetime.now() - start_time).total_seconds()
            
            self.logger.info("Query executed successfully", extra={
                "duration_seconds": duration,
                "rows_returned": len(results)
            })
            
            return {
                "status": "success",
                "data": results,
                "row_count": len(results),
                "duration_seconds": duration
            }
        except Exception as e:
            duration = (datetime.now() - start_time).total_seconds()
            self.logger.error(f"Query execution failed: {str(e)}", extra={
                "error_type": type(e).__name__,
                "duration_seconds": duration,
                "query": query[:100]
            })
            return {
                "status": "error",
                "error": str(e),
                "error_type": type(e).__name__
            }
        finally:
            self.disconnect()
    
    def validate_inputs(self, **kwargs) -> bool:
        """Ensure query is not empty and safe."""
        query = kwargs.get("query", "").strip()
        if not query:
            return False
        # Add SQL injection prevention checks
        dangerous_keywords = ["DROP", "DELETE FROM", "TRUNCATE"]
        return not any(kw in query.upper() for kw in dangerous_keywords)
```

### Tool Usage in Agents

```python
# agents/search_agent.py
from google.adk.agents import LlmAgent
from tools.api_tools import search_web, get_weather

def create_search_agent() -> LlmAgent:
    """Create agent with web search and weather tools."""
    return LlmAgent(
        name="search_agent",
        model="gemini-2.5-flash",
        description="Searches the web and retrieves information",
        instruction="""You are a research assistant. Help users find information by:
        1. Using search_web tool for general queries
        2. Using get_weather tool for weather-related questions
        3. Combining multiple tool calls if needed
        4. Providing clear, sourced answers""",
        tools=[search_web, get_weather]
    )
```

---

## Logging & Debugging

### Centralized Logging Setup

```python
# core/logger.py
import logging
import logging.config
import json
from datetime import datetime
from typing import Any
import structlog
from google.cloud import logging as cloud_logging
from core.config import settings

def setup_logging(
    level: str = "INFO",
    format: str = "json",
    use_cloud_logging: bool = False
):
    """
    Initialize comprehensive logging system.
    
    Args:
        level: Log level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
        format: Log format (json or text)
        use_cloud_logging: Whether to use Google Cloud Logging
    """
    
    # Remove existing handlers
    root = logging.getLogger()
    for handler in root.handlers[:]:
        root.removeHandler(handler)
    
    # Configure structlog
    structlog.configure(
        processors=[
            structlog.stdlib.filter_by_level,
            structlog.stdlib.add_logger_name,
            structlog.stdlib.add_log_level,
            structlog.stdlib.PositionalArgumentsFormatter(),
            structlog.processors.TimeStamper(fmt="iso"),
            structlog.processors.StackInfoRenderer(),
            structlog.processors.format_exc_info,
            structlog.processors.UnicodeDecoder(),
            (structlog.processors.JSONRenderer() 
             if format == "json" 
             else structlog.dev.ConsoleRenderer()),
        ],
        context_class=dict,
        logger_factory=structlog.stdlib.LoggerFactory(),
        cache_logger_on_first_use=True,
    )
    
    # Configure standard logging
    config = {
        "version": 1,
        "disable_existing_loggers": False,
        "formatters": {
            "json": {
                "format": "%(message)s",
            },
            "text": {
                "format": "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
            }
        },
        "handlers": {
            "console": {
                "class": "logging.StreamHandler",
                "formatter": format.lower(),
                "stream": "ext://sys.stdout",
            },
        },
        "loggers": {
            "": {
                "handlers": ["console"],
                "level": level.upper(),
                "propagate": True,
            },
            "google.adk": {
                "level": "INFO",
            },
            "google.genai": {
                "level": "WARNING",
            },
        }
    }
    
    logging.config.dictConfig(config)
    
    if use_cloud_logging:
        client = cloud_logging.Client()
        client.setup_logging()
    
    return logging.getLogger(__name__)

class StructuredLogger:
    """Wrapper for structured logging with context."""
    
    def __init__(self, name: str):
        self.logger = structlog.get_logger(name)
        self.context = {}
    
    def set_context(self, **kwargs):
        """Set context variables for all subsequent logs."""
        self.context.update(kwargs)
    
    def info(self, message: str, **extra):
        """Log info level with context."""
        self.logger.info(message, **{**self.context, **extra})
    
    def error(self, message: str, exception: Exception = None, **extra):
        """Log error level with context and exception info."""
        exc_info = {
            "exception_type": type(exception).__name__,
            "exception_message": str(exception)
        } if exception else {}
        self.logger.error(message, **{**self.context, **extra, **exc_info})
    
    def debug(self, message: str, **extra):
        """Log debug level with context."""
        self.logger.debug(message, **{**self.context, **extra})
    
    def warning(self, message: str, **extra):
        """Log warning level with context."""
        self.logger.warning(message, **{**self.context, **extra})
```

### Usage in Code

```python
# agents/my_agent.py
from core.logger import StructuredLogger

logger = StructuredLogger(__name__)

# Set context for request
logger.set_context(
    agent_id="search_agent",
    user_id="user123",
    session_id="session456"
)

# Structured logging
logger.info("Agent initialized", model="gemini-2.5-flash", tools_count=3)
logger.error("Tool execution failed", exception=e, tool_name="search_web")
```

### Debugging Best Practices

```python
# core/debug_utils.py
import json
from typing import Any, Dict
from google.genai import types
from core.logger import StructuredLogger

logger = StructuredLogger(__name__)

def log_agent_event(event: Any, agent_name: str):
    """Log agent execution event for debugging."""
    event_data = {
        "agent": agent_name,
        "event_type": getattr(event, "type", "unknown"),
        "author": getattr(event, "author", "unknown"),
        "timestamp": datetime.now().isoformat()
    }
    
    if hasattr(event, "content") and event.content:
        content_preview = str(event.content.parts[0].text)[:200]
        event_data["content_preview"] = content_preview
    
    logger.debug("Agent event", **event_data)

def log_tool_call(tool_name: str, args: Dict[str, Any], result: Any):
    """Log tool invocation and result."""
    logger.info(
        "Tool called",
        tool_name=tool_name,
        args=str(args)[:100],
        result_type=type(result).__name__
    )

def debug_session_state(session: Any, agent_name: str):
    """Dump session state for debugging."""
    try:
        state_dump = json.dumps(dict(session.state), indent=2, default=str)
        logger.debug(
            "Session state",
            agent=agent_name,
            state_keys=list(session.state.keys())
        )
    except Exception as e:
        logger.error(f"Failed to dump session state: {str(e)}")
```

---

## Modularity Patterns

### Pattern 1: Tool Composition

```python
# tools/composite_tools.py
from typing import List
from tools.base import BaseTool

class CompositeSearchTool(BaseTool):
    """Combines web search with result filtering."""
    
    def __init__(self):
        super().__init__(
            "composite_search",
            "Advanced search with filtering and ranking"
        )
    
    def execute(self, query: str, filters: dict = None, **kwargs) -> dict:
        """Execute composite search operation."""
        self.logger.info("Composite search", extra={"query": query})
        
        # Step 1: Web search
        raw_results = self._web_search(query)
        
        # Step 2: Filter results
        filtered = self._filter_results(raw_results, filters or {})
        
        # Step 3: Rank results
        ranked = self._rank_results(filtered)
        
        return {"status": "success", "results": ranked}
    
    def _web_search(self, query: str) -> List[dict]:
        """Step 1: Get raw search results."""
        self.logger.debug("Web search step", extra={"query": query})
        return [{"title": "Result 1", "score": 0.9}]
    
    def _filter_results(self, results: List[dict], filters: dict) -> List[dict]:
        """Step 2: Filter results by criteria."""
        self.logger.debug("Filter step", extra={"filter_count": len(filters)})
        return results
    
    def _rank_results(self, results: List[dict]) -> List[dict]:
        """Step 3: Rank by relevance."""
        self.logger.debug("Rank step", extra={"result_count": len(results)})
        return sorted(results, key=lambda x: x.get("score", 0), reverse=True)
```

### Pattern 2: Agent Composition

```python
# agents/composite_agents.py
from google.adk.agents import LlmAgent
from agents.base import AgentFactory

def create_research_team() -> tuple[LlmAgent, LlmAgent, LlmAgent]:
    """Create a team of specialized research agents."""
    
    # Agent 1: Researcher
    researcher = AgentFactory.create_agent(
        name="researcher",
        description="Searches for and gathers information",
        instruction="Search for relevant information about the topic.",
        tools=[search_web_tool]
    )
    
    # Agent 2: Analyst
    analyst = AgentFactory.create_agent(
        name="analyst",
        description="Analyzes and synthesizes information",
        instruction="Analyze the gathered information and identify key insights.",
        tools=[analysis_tool]
    )
    
    # Agent 3: Synthesizer
    synthesizer = AgentFactory.create_agent(
        name="synthesizer",
        description="Creates coherent summaries",
        instruction="Create a clear, concise summary of the analysis.",
        tools=[]
    )
    
    return researcher, analyst, synthesizer

# Use in orchestrator
def create_orchestrator() -> LlmAgent:
    """Create orchestrator for research team."""
    researcher, analyst, synthesizer = create_research_team()
    
    return LlmAgent(
        name="research_orchestrator",
        model="gemini-2.5-flash",
        description="Orchestrates research process",
        instruction="""You have three specialized agents available:
        1. researcher - gathers information
        2. analyst - analyzes information
        3. synthesizer - creates summaries
        
Delegate tasks to the appropriate agent and combine results.""",
        sub_agents=[researcher, analyst, synthesizer]
    )
```

### Pattern 3: Configuration-Driven Modularity

```python
# config/agent_configs.yaml
agents:
  search_agent:
    name: search_agent
    model: gemini-2.5-flash
    description: Web search agent
    temperature: 0.7
    tools:
      - search_web
      - get_weather
    instructions: |
      You are a research assistant. Search for information when needed.
  
  analysis_agent:
    name: analysis_agent
    model: gemini-2.5-flash
    description: Data analysis agent
    temperature: 0.3
    tools:
      - query_database
      - compute_statistics
    instructions: |
      You are an analyst. Analyze data carefully and provide insights.

# agents/configurable.py
import yaml
from agents.base import AgentFactory
from typing import Dict, Any

def load_agents_from_config(config_file: str) -> Dict[str, Any]:
    """Load agents from YAML configuration."""
    with open(config_file, 'r') as f:
        config = yaml.safe_load(f)
    
    agents = {}
    for agent_name, agent_config in config['agents'].items():
        agent = AgentFactory.create_agent(
            name=agent_config['name'],
            description=agent_config['description'],
            instruction=agent_config['instructions'],
            model=agent_config.get('model'),
            temperature=agent_config.get('temperature', 0.7)
        )
        agents[agent_name] = agent
    
    return agents
```

---

## Multi-Agent Systems

### Agent-to-Agent Communication

```python
# agents/multi_agent_system.py
from google.adk.agents import LlmAgent
from core.logger import StructuredLogger

logger = StructuredLogger(__name__)

class MultiAgentSystem:
    """Manages communication between multiple agents."""
    
    def __init__(self, agents: dict[str, LlmAgent]):
        """
        Initialize system with agents.
        
        Args:
            agents: Dictionary mapping agent names to LlmAgent instances
        """
        self.agents = agents
        self.message_log = []
    
    def route_message(
        self,
        query: str,
        target_agent: str,
        context: dict = None
    ) -> str:
        """
        Route a message to a specific agent.
        
        Args:
            query: Message to send
            target_agent: Name of target agent
            context: Additional context for the agent
        
        Returns:
            Agent response
        """
        if target_agent not in self.agents:
            logger.error(f"Agent not found: {target_agent}")
            return "Error: Agent not found"
        
        logger.info(
            "Message routed",
            from_system=True,
            to_agent=target_agent,
            query_length=len(query)
        )
        
        agent = self.agents[target_agent]
        # Execute agent with query
        response = self._execute_agent(agent, query, context or {})
        
        self.message_log.append({
            "target": target_agent,
            "query": query,
            "response": response
        })
        
        return response
    
    def _execute_agent(self, agent: LlmAgent, query: str, context: dict) -> str:
        """Execute agent and return response."""
        # Implementation based on Runner
        logger.debug(f"Executing agent: {agent.name}", context_keys=list(context.keys()))
        # Run agent and return result
        return "Agent response"

# Create multi-agent system
agents = {
    "researcher": create_researcher_agent(),
    "analyst": create_analyst_agent(),
    "writer": create_writer_agent()
}

system = MultiAgentSystem(agents)

# Route messages
result = system.route_message(
    query="Research AI trends for 2024",
    target_agent="researcher",
    context={"industry": "tech"}
)
```

### Hierarchical Agent Structure

```python
# agents/hierarchical.py
from google.adk.agents import LlmAgent
from typing import List

class HierarchicalAgentTree:
    """Manages hierarchical agent structure."""
    
    def __init__(self, root_agent: LlmAgent):
        self.root = root_agent
        self.sub_agents: dict[str, List[LlmAgent]] = {}
    
    def add_sub_agents(self, parent_name: str, agents: List[LlmAgent]):
        """Add sub-agents to a parent agent."""
        self.sub_agents[parent_name] = agents
        logger.info(
            "Sub-agents added",
            parent=parent_name,
            sub_agent_count=len(agents)
        )
    
    def get_agent_info(self) -> dict:
        """Get hierarchical agent information."""
        return {
            "root": self.root.name,
            "hierarchy": self.sub_agents
        }

# Create hierarchy
root = AgentFactory.create_agent(
    name="root_coordinator",
    description="Coordinates all sub-teams",
    instruction="Coordinate the work of research and analysis teams"
)

research_team = [
    create_researcher_agent(),
    create_verifier_agent()
]

analysis_team = [
    create_analyst_agent(),
    create_visualizer_agent()
]

tree = HierarchicalAgentTree(root)
tree.add_sub_agents("research", research_team)
tree.add_sub_agents("analysis", analysis_team)
```

---

## Deployment Guide

### Local Development

```python
# scripts/run_local.py
import asyncio
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types
from agents.root_agent import create_root_agent
from core.logger import setup_logging, StructuredLogger

logger = StructuredLogger(__name__)

async def run_local_agent():
    """Run agent locally with session management."""
    
    # Setup
    setup_logging(level="DEBUG", format="text")
    agent = create_root_agent()
    session_service = InMemorySessionService()
    runner = Runner(
        agent=agent,
        app_name="my_adk_agent",
        session_service=session_service
    )
    
    logger.info("Starting local agent", agent_name=agent.name)
    
    # Create session
    session = await session_service.create_session(
        app_name="my_adk_agent",
        user_id="user_local",
        session_id="dev_session"
    )
    
    # Example interaction
    queries = [
        "Search for recent AI developments",
        "What are the key trends?",
        "Summarize in one sentence"
    ]
    
    for query in queries:
        logger.info("Processing query", query=query[:100])
        
        content = types.Content(
            role='user',
            parts=[types.Part(text=query)]
        )
        
        async for event in runner.run_async(
            user_id="user_local",
            session_id="dev_session",
            new_message=content
        ):
            if event.is_final_response():
                response = event.content.parts[0].text
                logger.info("Agent response received", response_length=len(response))
                print(f"\nAgent: {response}\n")

if __name__ == "__main__":
    asyncio.run(run_local_agent())

# Run:
# uv run scripts/run_local.py
```

### Web Interface

```bash
# Development UI for testing agents
adk web

# Interactive testing at http://localhost:8000
```

### Docker Deployment

```dockerfile
# Dockerfile
FROM python:3.12-slim

WORKDIR /app

# Install uv
RUN pip install uv

# Copy project files
COPY . .

# Install dependencies with uv
RUN uv sync --frozen

# Run agent
CMD ["uv", "run", "scripts/run_local.py"]
```

Build and run:
```bash
# Build image
docker build -t my-adk-agent:latest .

# Run container
docker run -e GOOGLE_API_KEY=$GOOGLE_API_KEY my-adk-agent:latest
```

### Vertex AI Deployment

```bash
# Requires pyproject.toml with all dependencies listed

# Create deployment
gcloud adk agents deploy \
  --name "my-adk-agent" \
  --source . \
  --project $GOOGLE_CLOUD_PROJECT \
  --location us-central1

# List deployments
gcloud adk agents list --project $GOOGLE_CLOUD_PROJECT

# View logs
gcloud logging read "resource.type=cloud_run_revision AND resource.labels.service_name=my-adk-agent" \
  --limit 50 \
  --format json
```

### CI/CD Integration (GitHub Actions)

```yaml
# .github/workflows/deploy.yml
name: Deploy ADK Agent

on:
  push:
    branches: [main]

jobs:
  deploy:
    runs-on: ubuntu-latest
    
    steps:
      - uses: actions/checkout@v3
      
      - name: Set up Python 3.12
        uses: actions/setup-python@v4
        with:
          python-version: '3.12'
      
      - name: Install uv
        run: pip install uv
      
      - name: Install dependencies
        run: uv sync --frozen
      
      - name: Run tests
        run: uv run pytest tests/ --cov
      
      - name: Lint with ruff
        run: uv run ruff check .
      
      - name: Format check
        run: uv run black --check .
      
      - name: Authenticate to Google Cloud
        uses: google-github-actions/auth@v1
        with:
          credentials_json: ${{ secrets.GCP_SA_KEY }}
      
      - name: Deploy to Vertex AI
        run: |
          gcloud adk agents deploy \
            --name "my-adk-agent" \
            --source . \
            --project ${{ secrets.GCP_PROJECT_ID }} \
            --location us-central1
```

---

## Testing & Evaluation

### Unit Testing

```python
# tests/test_agents.py
import pytest
from google.genai import types
from agents.search_agent import create_search_agent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService

@pytest.fixture
def search_agent():
    """Create agent for testing."""
    return create_search_agent()

@pytest.fixture
async def runner_setup(search_agent):
    """Setup runner and session."""
    session_service = InMemorySessionService()
    runner = Runner(
        agent=search_agent,
        app_name="test_app",
        session_service=session_service
    )
    return runner, session_service

@pytest.mark.asyncio
async def test_search_agent_responds(runner_setup):
    """Test that agent responds to queries."""
    runner, session_service = runner_setup
    
    session = await session_service.create_session(
        app_name="test_app",
        user_id="test_user",
        session_id="test_session"
    )
    
    query = types.Content(
        role='user',
        parts=[types.Part(text="Search for Python trends")]
    )
    
    response_received = False
    async for event in runner.run_async(
        user_id="test_user",
        session_id="test_session",
        new_message=query
    ):
        if event.is_final_response():
            response_received = True
            assert event.content is not None
            assert len(event.content.parts) > 0
    
    assert response_received, "Agent did not return a final response"

@pytest.mark.asyncio
async def test_agent_uses_tools(runner_setup):
    """Test that agent uses available tools."""
    runner, session_service = runner_setup
    
    session = await session_service.create_session(
        app_name="test_app",
        user_id="test_user",
        session_id="tool_test"
    )
    
    # Query that should trigger tool use
    query = types.Content(
        role='user',
        parts=[types.Part(text="What is the weather in NYC?")]
    )
    
    tool_called = False
    async for event in runner.run_async(
        user_id="test_user",
        session_id="tool_test",
        new_message=query
    ):
        # Log events to detect tool calls
        if hasattr(event, 'type') and 'tool' in str(event.type).lower():
            tool_called = True
    
    # Assert based on expected behavior
    # (may need adjustment based on actual event structure)
```

### Tool Testing

```python
# tests/test_tools.py
import pytest
from tools.api_tools import search_web, get_weather

def test_search_web_returns_dict():
    """Test that search returns proper structure."""
    result = search_web("Python")
    
    assert isinstance(result, dict)
    assert "status" in result
    assert result["status"] == "success"
    assert "results" in result
    assert isinstance(result["results"], list)

def test_search_web_handles_errors():
    """Test error handling in search."""
    # Test with empty query
    result = search_web("")
    
    # Should return error gracefully
    assert isinstance(result, dict)
    assert "status" in result

def test_get_weather_returns_structured_data():
    """Test weather tool returns correct structure."""
    result = get_weather("New York")
    
    assert isinstance(result, dict)
    assert "status" in result
    assert result["status"] == "success"
    assert "weather" in result
    assert "temperature" in result["weather"]

@pytest.mark.parametrize("city", ["NYC", "London", "Tokyo"])
def test_get_weather_multiple_cities(city):
    """Test weather tool with multiple cities."""
    result = get_weather(city)
    assert result["status"] == "success"
    assert result["city"] == city
```

### Evaluation Sets

```json
{
  "test_name": "search_agent_evaluation",
  "test_cases": [
    {
      "id": "search_001",
      "query": "What are the latest AI developments in 2024?",
      "expected_contains": ["AI", "2024", "development"],
      "min_response_length": 100
    },
    {
      "id": "search_002",
      "query": "Tell me about Python programming",
      "expected_contains": ["Python", "programming"],
      "min_response_length": 100
    }
  ]
}
```

Run evaluation:
```bash
uv run adk eval . evaluation_set.json
```

---

## Troubleshooting

### Common Issues

#### Issue 1: "Agent not found" in multi-agent system
**Solution:** Ensure agent names match exactly (case-sensitive)
```python
# WRONG
system.route_message(query, "Search_Agent")  # vs sub_agents["search_agent"]

# CORRECT
system.route_message(query, "search_agent")
```

#### Issue 2: Tool invocation failures
**Solution:** Check tool signatures and logging
```python
def debug_tool_issue():
    logger = StructuredLogger(__name__)
    
    try:
        result = my_tool(arg1="value")
        logger.info("Tool executed", result=result)
    except Exception as e:
        logger.error("Tool failed", exception=e)
        logger.debug("Tool arguments", arg1="value")
```

#### Issue 3: Session state not persisting
**Solution:** Ensure proper session service configuration
```python
# Use persistent session service for production
from google.adk.sessions import FirestoreSessionService

session_service = FirestoreSessionService(
    project_id=settings.google_cloud_project
)
```

#### Issue 4: Memory/Token limits exceeded
**Solution:** Implement context management
```python
from google.adk.agents import LlmAgent
from google.genai import types

agent = LlmAgent(
    name="optimized_agent",
    model="gemini-2.5-flash",
    generate_content_config=types.GenerateContentConfig(
        max_output_tokens=1024,  # Limit output
        top_p=0.8  # Reduce output diversity
    ),
    include_contents='none'  # Don't include history
)
```

---

## Best Practices Checklist

- [ ] All agents have unique, descriptive names
- [ ] All tools have logging at entry and exit points
- [ ] Environment variables are used for all secrets
- [ ] Error handling is comprehensive with structured logging
- [ ] Tools are modular and single-responsibility
- [ ] Agent instructions are clear and provide examples
- [ ] Input/output schemas are defined for structured agents
- [ ] Multi-agent systems have explicit communication patterns
- [ ] Code is tested with unit and integration tests
- [ ] Deployment uses frozen dependency locks
- [ ] Monitoring and alerting are configured
- [ ] Documentation is up-to-date
- [ ] Logging is structured and machine-parseable
- [ ] Code follows PEP 8 style guide
- [ ] Type hints are used throughout codebase

---

## References

- [Official ADK Documentation](https://google.github.io/adk-docs/)
- [ADK Python GitHub Repository](https://github.com/google/adk-python)
- [Google Gemini API Docs](https://ai.google.dev/docs)
- [uv Package Manager](https://github.com/astral-sh/uv)
- [Vertex AI Agent Engine](https://cloud.google.com/docs/generative-ai/agent-builder)

---

## Support & Community

- **Issues:** Report bugs on [GitHub](https://github.com/google/adk-python/issues)
- **Discussions:** Join the [ADK Community](https://github.com/google/adk-python/discussions)
- **Documentation:** Check [ADK Docs](https://google.github.io/adk-docs/)

---

**Last Updated:** December 2024  
**ADK Version:** 1.19.0+  
**Maintained By:** Your Team