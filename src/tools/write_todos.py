from langchain_core.tools import BaseTool
from pydantic import BaseModel, Field
from typing import List, Type

class WriteTodosInput(BaseModel):
    todos: List[str] = Field(..., description="The list of todos to write")

class WriteTodos(BaseTool):
    # ADD TYPE ANNOTATIONS (: str) HERE
    name: str = "write_todos"
    description: str = "Writes a list of todos to the agent state"
    args_schema: Type[BaseModel] = WriteTodosInput

    def _run(self, todos: List[str]):
        return todos

write_todos = WriteTodos()