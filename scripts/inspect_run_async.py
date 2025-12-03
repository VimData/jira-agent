import sys
import os
sys.path.append(os.getcwd())
from google.adk.agents import LlmAgent
import inspect

print(f"Docstring for run_async:\n{LlmAgent.run_async.__doc__}")
