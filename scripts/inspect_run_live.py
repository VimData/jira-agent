import sys
import os
sys.path.append(os.getcwd())
from google.adk.agents import LlmAgent
import inspect

print(f"Module: {LlmAgent.__module__}")
print(f"Docstring for run_live:\n{LlmAgent.run_live.__doc__}")
