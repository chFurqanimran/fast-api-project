from fastapi import FastAPI,HTTPException,Query
import uvicorn
from typing import Optional
app=FastAPI()
items=[]

@app.post('/post')
def create_item(
    name:str=Query(...),
    price: Optional[int]=Query(None)):
    item_id=len(items)+1
    new_item={
        'id':item_id,
        'name':name,
        'price':price
    }
    items.append(new_item)
    return{
        "message":"item created successfully ",
        "item":new_item
    }



@app.get("/items")
def list_items():
    return {
        "total_items":len(items),
        "items":items
    }



@app.put("/items/{item_id}")
def update_item(
    item_id: int,
    name: Optional[str] = Query(None),
    price: Optional[int] = Query(None)
):
    for item in items:
        if item["id"] == item_id:
            if name is not None:
                item["name"] = name
            if price is not None:
                item["price"] = price
            
            return {
                "message":"Item updated successfully!",
                "updated_item": item
            }

    raise HTTPException(status_code=404, detail="Item not found")

@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    for item in items:
        if item["id"] == item_id:
            items.remove(item)
            return {"message": f"Item with ID {item_id} deleted successfully!"}
    raise HTTPException(status_code=404, detail="Item not found")

@app.get("/items/search")
def search_items(name: str =Query(...)):
    result=[]
    for item in items:
        if name.lower() in item["name"].lower():
            result.append(item)

    if len(result) == 0:
        raise HTTPException(status_code=404, detail="No matching items found")
    
    return {
        "search_name": name,
        "results": result
    }




if __name__ == '__main__':
    uvicorn.run(
        'main:app',
        reload=True,
        
    )
    
