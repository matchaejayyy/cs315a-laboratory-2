# 1 422 Unprocessable Entity
from typing_extensions import Optional
from fastapi import FastAPI
from fastapi import Path, Query

app = FastAPI()


@app.post("/items/{item_id}")
async def create_item(item_id: int = Path(..., gt=0), price: float = Query(..., gt=0)):
    return {"item_id": item_id, "price": price}


# 2. {"query": "all"}


@app.get("/search")
async def search(term: Optional[str] = Query("all")):
    return {"query": term}


# 3.
# @app.get("/data/{item_id}")
# async def get_data(item_id: int = Query(...)):
#    return {"id": item_id}


# 4. PUT
@app.get("/user/update_name")
async def update_name(user_id: int, new_name: str):
    db[user_id] = new_name
    return {"status": "update"}


# 5. 422 Unporcessable entity because "name or string" cannot be praised as int
@app.get("/items/{item_id}")
async def read_item(item_id: int):
    return {"item_id": item_id}


# 6.
@app.get("/check")
async def check(flag: bool = Query(False)):
    return {"flag": flag}


# 7. 200 OK

# 8. db.pool(key, None)

#Code Analysis
from typing import Optional
from fastapi import FastAPI, Path, Query

app = FastAPI()


@app.get("/inventory/{item_id}")
async def get_inventory_item(
    item_id: int = Path(..., gt=0),
    category: Optional[str] = Query("Electronics", max_length=30),
    discount: Optional[float] = Query(0.0, ge=0.0, le=100.0),
):
    return {"item_id": item_id, "category": category, "discount": discount}
