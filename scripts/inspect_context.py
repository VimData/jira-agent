import sys
import os
sys.path.append(os.getcwd())
from google.adk.agents.invocation_context import InvocationContext
import inspect

print(inspect.signature(InvocationContext.__init__))
