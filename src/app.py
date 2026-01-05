import streamlit as st
import sys
import os

# Ensure the root 'src' is visible
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

try:
    from graph.state_graph import app
    from memory.vfs import get_initial_state
except ImportError:
    from src.graph.state_graph import app
    from src.memory.vfs import get_initial_state

# ... rest of your Streamlit code