import sys
import os
sys.path.append(os.getcwd())
import google.adk.agents
import inspect

# Try to find InvocationContext in agents package
print("Searching in google.adk.agents...")
for name, obj in inspect.getmembers(google.adk.agents):
    if name == "InvocationContext":
        print(f"Found InvocationContext in {obj}")

# Try to find where LlmAgent imports it from
from google.adk.agents import LlmAgent
print(f"LlmAgent module: {LlmAgent.__module__}")
