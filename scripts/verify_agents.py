import sys
import os
import importlib

# Add project root to sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# List of agents to verify
agents_to_verify = [
    "business_analyst",
    "project_manager",
    "team_lead",
    "tech_lead"
]

print("Verifying agents and their tools...")

all_agents_loaded_successfully = True

for agent_name in agents_to_verify:
    try:
        # Dynamically import the agent module
        module = importlib.import_module(f"agents.{agent_name}.agent")
        print(f"✅ Successfully imported agents.{agent_name}.agent")
        
        # Check for the 'agent' object
        if hasattr(module, "agent"):
            print(f"  - Found 'agent' object in {agent_name}")
            if hasattr(module.agent, "instruction"):
                print(f"  - Instruction length: {len(module.agent.instruction)}")
            else:
                print(f"  ⚠️ 'agent' object in {agent_name} has no 'instruction' attribute.")
        else:
            print(f"  ❌ 'agent' object not found in {agent_name}")
            all_agents_loaded_successfully = False

        # Check for the corresponding tool object (e.g., business_analyst_tool)
        tool_name = f"{agent_name}_tool"
        if hasattr(module, tool_name):
             print(f"  - Found '{tool_name}' object in {agent_name}")
        else:
             print(f"  ❌ '{tool_name}' object not found in {agent_name}")
             all_agents_loaded_successfully = False
            
    except ImportError as e:
        print(f"❌ Failed to import {agent_name}.agent: {e}")
        all_agents_loaded_successfully = False
    except Exception as e:
        print(f"❌ Error verifying {agent_name}: {e}")
        all_agents_loaded_successfully = False

if all_agents_loaded_successfully:
    print("\nAll agents and their tools verified successfully.")
else:
    print("\nSome agents or their tools failed verification.")
    sys.exit(1)


