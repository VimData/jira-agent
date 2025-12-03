# ADK Project Learnings & Patterns

## Project Structure
The project follows a modular structure where each agent is encapsulated in its own directory:
```
agents/
├── agent.py     # Root agent (orchestrator)
├── business_analyst/
│   ├── __init__.py  # Exports 'agent' and 'tool'
│   ├── agent.py     # Defines LlmAgent
│   └── prompt.md    # System instruction
├── project_manager/
├── team_lead/
├── tech_lead/
└── verify_agents.py
```
The `agents/agent.py` orchestrates the sub-agents.

## Programmatic Agent Execution
To run an agent programmatically (e.g., as a tool for another agent), we use the `Runner` class from `google.adk`.

### Key Components
- **Runner**: Manages the execution of an agent.
- **InMemorySessionService**: Handles session state without needing a persistent database.
- **Event**: The output object yielded by the runner.

### Synchronous Execution Pattern
```python
from google.adk import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types

def run_agent_sync(agent, user_input: str):
    runner = Runner(
        agent=agent,
        session_service=InMemorySessionService()
    )
    
    responses = []
    # Runner.run yields events
    for event in runner.run(
        user_id="system",
        session_id="session-1",
        new_message=types.Content(parts=[types.Part(text=user_input)])
    ):
        # Extract text from the event (structure depends on Event class)
        # Typically looking for model responses
        pass 
    return responses
```

## Agent-as-a-Tool Pattern
To allow the root agent to "consult" a sub-agent, we wrap the sub-agent's execution in a tool function.

1.  **Define the Tool Function**: A python function that takes a query string.
2.  **Initialize Runner**: Create a `Runner` instance with the target sub-agent.
3.  **Execute**: Call `runner.run()` with the query.
4.  **Format Output**: Collect the agent's response and return it as a string.

This allows the root agent to use the sub-agent just like any other tool (e.g., `consult_business_analyst(query="Analyze this requirement")`).
