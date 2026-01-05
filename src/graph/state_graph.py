import sys
import os

# This adds the root directory to the path regardless of where you run it from
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    from memory.vfs import get_initial_state
except ImportError:
    from src.memory.vfs import get_initial_state

from langsmith import traceable

class App:
    def __init__(self):
        self.state = get_initial_state()

    @traceable(name="DeepAgent_Invoke")
    def invoke(self, input_data):
        # Use a flexible import for the agent
        try:
            from agents.supervisor_agent import supervisor_agent
        except ImportError:
            from src.agents.supervisor_agent import supervisor_agent
        
        if not self.state["input"]:
            self.state["input"] = input_data.get("input", "")
            
        result = supervisor_agent(self.state)
        self.state.update(result)
        return self.state

app = App()