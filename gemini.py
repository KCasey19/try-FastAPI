from fastapi import FastAPI, APIRouter
from pydantic import BaseModel 

class ItemSchema(BaseModel):
    name: str
    price: float

# 1. Initialize the main Application
app = FastAPI(title="My Simple App")

# 2. Initialize a Router (Normally you'd put this in a separate file to organize code)
items_router = APIRouter(prefix="/items")

# A simple "fake database" so we can see the data change
fake_db = {
    1: {"name": "Apple", "status": "fresh"}
}

# --- MAIN APP ROUTE ---

# @app.get: Read data from the main app directly
@app.get("/")
def read_home():
    return {"message": "Welcome to the API! Go to /docs to test it."}


# --- ROUTER ROUTES (Handles everything under /items) ---

# @router.get: Read data
@items_router.get("/{item_id}")
def get_item(item_id: int):
    return fake_db.get(item_id, {"error": "Item not found"})

# @router.post: Create new data
@items_router.post("/")
def create_item(name: str, status: str):
    new_id = len(fake_db) + 1
    fake_db[new_id] = {"name": name, "status": status}
    return {"message": "Item created", "data": fake_db[new_id]}

# @router.put: Completely replace existing data
@items_router.put("/{item_id}")
def replace_item(item_id: int, name: str, status: str):
    # Overwrites the entire dictionary entry
    fake_db[item_id] = {"name": name, "status": status}
    return {"message": "Item completely replaced", "data": fake_db[item_id]}

# @router.patch: Partially update existing data
@items_router.patch("/{item_id}")
def update_item_status(item_id: int, status: str):
    # Only updates the status, leaves the name alone
    if item_id in fake_db:
        fake_db[item_id]["status"] = status
    return {"message": "Item partially updated", "data": fake_db.get(item_id)}

# @router.delete: Remove data
@items_router.delete("/{item_id}")
def delete_item(item_id: int):
    fake_db.pop(item_id, None)
    return {"message": f"Item {item_id} deleted"}

# --- CONNECT ROUTER TO APP ---

# Tell the main app to include all the routes we defined in the router
app.include_router(items_router)
