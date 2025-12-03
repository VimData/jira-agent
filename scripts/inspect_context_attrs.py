import sys
import os
sys.path.append(os.getcwd())
from google.adk.agents.invocation_context import InvocationContext

ctx = InvocationContext()
print(dir(ctx))
