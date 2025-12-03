import sys
import os
sys.path.append(os.getcwd())
import google.adk.agents
import inspect

# Find Event class
for name, obj in inspect.getmembers(google.adk.agents):
    if name == "Event":
        print(f"Found Event in {obj}")
        print(inspect.signature(obj.__init__))
        # Print properties/fields if possible
        try:
            print(obj.__annotations__)
        except:
            pass
