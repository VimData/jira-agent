import sys
import os
sys.path.append(os.getcwd())
from google.adk.tools.agent_tool import AgentTool
import inspect

print(f"AgentTool module: {AgentTool.__module__}")
print(inspect.signature(AgentTool.__init__))
print(dir(AgentTool))
