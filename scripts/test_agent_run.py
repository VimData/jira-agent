import sys
import os
sys.path.append(os.getcwd())
from agents.business_analyst import agent

print(f"Agent type: {type(agent)}")
# We won't actually run it against Gemini to save time/quota, 
# but we can inspect the method signature or try to run it with a mock if possible.
# Actually, let's just inspect the run_live method signature.
import inspect
print(inspect.signature(agent.run_live))
