import sys
import os
sys.path.append(os.getcwd())
from google.adk import Runner
import inspect

print(f"Runner module: {Runner.__module__}")
print(inspect.signature(Runner.__init__))
print(dir(Runner))
