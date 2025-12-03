import sys
import os
sys.path.append(os.getcwd())
import google.adk.types
import inspect

# Find Event class
for name, obj in inspect.getmembers(google.adk.types):
    if name == "Event":
        print(f"Found Event in {obj}")
        print(inspect.signature(obj.__init__))
        try:
            print(obj.__annotations__)
        except:
            pass
