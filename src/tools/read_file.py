from langchain_core.tools import BaseTool
from pydantic import BaseModel, Field
from typing import Type

class ReadFileInput(BaseModel):
    filename: str = Field(..., description="The name of the file to read")

class ReadFile(BaseTool):
    name: str = "read_file"
    description: str = "Reads data from the virtual file system"
    args_schema: Type[BaseModel] = ReadFileInput

    def _run(self, filename: str, state: dict):
        # Accessing the VFS from state
        files = state.get("files", {})
        return files.get(filename, "File not found.")

read_file = ReadFile()