from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()

# Inventory data
inventory = [
    {
        "id": 1,
        "name": "Keyboard",
        "quantity": 10,
        "price": 1500.0
    },
    {
        "id": 2,
        "name": "Mouse",
        "quantity": 15,
        "price": 800.0
    }
]


# Pydantic Model
class InventoryItem(BaseModel):
    name: str
    quantity: int
    price: float


# Get all items
@app.get("/api/v1/inventory")
def get_inventory():
    return inventory


# Add new item
@app.post("/api/v1/inventory", status_code=status.HTTP_201_CREATED)
def add_item(item: InventoryItem):

    new_item = {
        "id": len(inventory) + 1,
        "name": item.name,
        "quantity": item.quantity,
        "price": item.price
    }

    inventory.append(new_item)

    return {
        "message": "Item added successfully",
        "item": new_item
    }


# Update item
@app.put("/api/v1/inventory/{item_id}")
def update_item(item_id: int, item: InventoryItem):

    for product in inventory:

        if product["id"] == item_id:

            product["name"] = item.name
            product["quantity"] = item.quantity
            product["price"] = item.price

            return {
                "message": "Item updated successfully",
                "item": product
            }

    raise HTTPException(
        status_code=404,
        detail="Item not found"
    )


# Delete item
@app.delete("/api/v1/inventory/{item_id}")
def delete_item(item_id: int):

    for product in inventory:

        if product["id"] == item_id:

            inventory.remove(product)

            return {
                "message": "Item deleted successfully"
            }

    raise HTTPException(
        status_code=404,
        detail="Item not found"
    )