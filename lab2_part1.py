#Problem 1
from typing import Optional, Dict
from fastapi import FastAPI, Path, Query

app = FastAPI()

prices_db: list[float] = [15.50, 99.99, 45.00, 250.00, 12.00, 500.25, 75.10]


@app.get("/prices")
async def get_prices(
    min_price: Optional[float] = Query(
        None,
        title="Minimum Filter",
        description="Minimum price",
        ge=0.0,
    ),
    max_price: Optional[float] = Query(
        None,
        title="Maximum Filter",
        description="Maximum price",
        le=1000.0,
    ),
) -> Dict[str, list[float]]:
    filtered_prices = prices_db
    if min_price is not None:
        filtered_prices = [price for price in filtered_prices if price >= min_price]
    if max_price is not None:
        filtered_prices = [price for price in filtered_prices if price <= max_price]
    return {"prices": filtered_prices}


#Problem2
employee_db: dict[int, str] = {
    1001: "Alice Johnson",
    1002: "Bob Smith",
    1003: "Charlie Davis",
}


@app.get("/employees/{emp_id}")
async def get_employee(
    emp_id: int = Path(
        ...,
        ge=1000,
        lt=10000,
        title="Employee ID Key",
        description="4-digit internal employee code",
    )
) -> Dict[str, object]:
    if emp_id in employee_db:
        return {"emp_id": emp_id, "name": employee_db[emp_id]}
    return {"error": "Employee record not found"}