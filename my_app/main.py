from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Dict

# 1. Initialize the FastAPI application
app = FastAPI()

# A simple in-memory database to store To-Do items
todos: List[Dict[str, str]] = []

# 2. Define the data structure (Schema) for a To-Do item
# Pydantic's BaseModel provides automatic data validation and documentation
class TodoItem(BaseModel):
    title: str
    description: str | None = None  # Optional field

# 3. Define the GET endpoint to read all To-Do items
@app.get("/todos/", response_model=List[TodoItem])
def get_todos():
    """Returns the list of all To-Do items."""
    return todos

# 4. Define the POST endpoint to create a new To-Do item
@app.post("/todos/", status_code=201) # Set a 201 Created status code
def create_todo(item: TodoItem):
    """Adds a new To-Do item to the list."""
    
    # item is automatically validated against the TodoItem Pydantic model
    # before this function is called.
    
    todos.append(item.model_dump()) # Add the item to our list
    return {"message": "Item created successfully", "item": item}