#Problem 1
from typing import Optional
from fastapi import FastAPI, Query,Dict

app = FastAPI()
prices_db : list[float] = [15.50 , 99.99 , 45.00 , 250.00 , 12.00 , 500.25 , 75.10]

@app.get("/prices")
async def get_prices(
  min_price: Optional [float] = Query(
    None, 
    Title= "Minimum Filter",
    description="Minimum price",
    ge = 0.0
  ),
  max_price: Optional [float] = Query(
    None,
    Title= "Maximum Filter",
    description="Maximum price",
    le = 1000.0
  ),
)-> Dict[str, list[float]]:
  filtered_prices = prices_db
  if min_price is not None:
    filtered_prices = [price for price in filtered_prices if price >= min_price]
    return {"prices": filtered_prices}
    if max_price is not None:
        filtered_prices = [price for price in filtered_prices if price <= max_price]
        return {"prices": filtered_prices}
      
 #Part 2