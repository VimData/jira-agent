import sys
import os
sys.path.append(os.getcwd())
import google.adk.tools
import inspect

print("Members of google.adk.tools:")
for name, obj in inspect.getmembers(google.adk.tools):
    print(name)

# Also check if it's directly under google.adk.agents
import google.adk.agents
print("\nMembers of google.adk.agents:")
for name, obj in inspect.getmembers(google.adk.agents):
    if "Tool" in name:
        print(name)
