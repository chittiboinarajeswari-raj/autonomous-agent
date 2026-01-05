import os
from dotenv import load_dotenv
load_dotenv()

from src.graph.state_graph import app
from src.memory.vfs import get_initial_state

def run_agent_loop():
    print("--- Autonomous Agent Terminal ---")
    print("Type 'exit' or 'quit' to stop the program.")
    print("Type 'reset' to clear the Virtual File System.")
    print("-" * 30)

    while True:
        user_input = input("\nEnter a task: ").strip()

        if user_input.lower() in ['exit', 'quit']:
            print("Shutting down agent. Goodbye.")
            break
        
        if user_input.lower() == 'reset':
            app.state = get_initial_state()
            print("Virtual File System and Task List have been cleared.")
            continue

        if not user_input:
            continue

        # Execute agent steps
        try:
            # Running multiple steps to complete the workflow
            for _ in range(3):
                result = app.invoke({"input": user_input})
            
            print(f"\n[TASKS]: {result['todos']}")
            print(f"[VFS FILES]: {list(result['files'].keys())}")
            print(f"[SUMMARY]: {result['combined_summary']}")
        except Exception as e:
            print(f"Error during execution: {e}")

if __name__ == "__main__":
    run_agent_loop()