from langchain_core.tools import BaseTool
from pydantic import BaseModel, Field
from typing import Type

class WriteFileInput(BaseModel):
    filename: str = Field(..., description="Name of the file to create")
    content: str = Field(..., description="Content to save in memory")

class WriteFile(BaseTool):
    name: str = "write_file"
    description: str = "Saves data to the virtual file system (Memory)"
    args_schema: Type[BaseModel] = WriteFileInput

    def _run(self, filename: str, content: str):
        return {"filename": filename, "content": content}

write_file = WriteFile()