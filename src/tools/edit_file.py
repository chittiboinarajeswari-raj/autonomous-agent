from langsmith import traceable

@traceable
def edit_file(state: dict, filename: str, old_text: str, new_text: str) -> str:
    """
    Finds specific text within a VFS file and replaces it with new text.
    
    Args:
        state (dict): The current LangGraph state containing the 'files' dictionary.
        filename (str): The name of the file to edit.
        old_text (str): The exact string to be replaced.
        new_text (str): The new string to insert.
        
    Returns:
        str: A success message or an error description.
    """
    # 1. Access the VFS from the state
    files = state.get("files", {})

    # 2. Check if the file exists
    if filename not in files:
        return f"Error: File '{filename}' was not found in the Virtual File System."

    # 3. Retrieve current content
    current_content = files[filename]

    # 4. Check if the text to replace exists in the file
    if old_text not in current_content:
        return f"Error: The text '{old_text}' was not found inside '{filename}'."

    # 5. Perform the replacement and update the state
    updated_content = current_content.replace(old_text, new_text)
    state["files"][filename] = updated_content

    return f"Successfully updated '{filename}'. Replaced '{old_text}' with '{new_text}'."