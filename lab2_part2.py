# Problem 3
from typing import Dict
from fastapi import FastAPI, Path, Query

app = FastAPI()

tasks_db: list[str] = [" Setup environment ", "Write unit tests", "Deploy application\n"]

@app.get("/tasks")
async def get_tasks() -> Dict[str, object]:
    return {"tasks": tasks_db, "total_count": len(tasks_db)}

@app.post("/tasks")
async def create_task(
    task_name: str = Query(..., min_length=3, max_length=50)
) -> Dict[str, object]:
    tasks_db.append(task_name)
    return {"tasks": tasks_db, "total_count": len(tasks_db)}

@app.delete("/tasks/{task_index}")
async def delete_task(
    task_index: int = Path(..., ge=0)
) -> Dict[str, object]:
    if 0 <= task_index < len(tasks_db):
        deleted_task = tasks_db.pop(task_index)
        return {"message": "Task removed", "deleted": deleted_task}
    return {"error": "Index out of range"}


# Problem 4

inventory_db: dict[int, str] = {
    501: " Mechanical Keyboard",
    502: " Ergonomic Mouse",
    503: "USB -C Hub",
}

@app.get("/inventory")
async def get_inventory() -> Dict[int, str]:
    return inventory_db
    

@app.get("/inventory/{item_id}")
async def get_inventory_item(
    item_id: int = Path(..., gt=0)
) -> Dict[str, object]:
    if item_id in inventory_db:
        return {"item_id": item_id, "item_name": inventory_db[item_id]}
    return {"error": "Item not found"}


@app.post("/inventory/{item_id}")
async def create_inventory_item(
    item_id: int = Path(..., gt=0),
    item_name: str = Query(..., min_length=2, max_length=30),
) -> Dict[str, object]:
    inventory_db[item_id] = item_name
    return {"message": "Item added", "item_id": item_id, "item_name": item_name}


@app.delete("/inventory/{item_id}")
async def delete_inventory_item(
    item_id: int = Path(..., gt=0)
) -> Dict[str, object]:
    if item_id in inventory_db:
        del inventory_db[item_id]
        return {"message": "Item removed", "item_id": item_id}
    return {"error": "Item not found"}