from fastapi import FastAPI, HTTPException
from models import Entitlement
from test_service import TestService

app = FastAPI()
items = []

@app.get("/")
def root():
    return {"message": "Hello, World!"}


@app.post("/items")
def create_item(item: str):
    items.append(item)
    return items
'''
@app.get("/items/{item_id}")
def get_item(item_id: int):
    if item_id < len(items):
        item = items[item_id]
    else:
        raise HTTPException(status_code=404, detail="Item not found")
    
    return item
'''

@app.post("/entitlements")
def create_entitlement(ent: dict):
    #id = TestService.create_entitlement_1(support_level = entitlement_level)
    #return {"id": id}
    entitlement = Entitlement(**ent)
    return TestService.create_entitlement_1(entitlement)

@app.get("/entitlements/{entitlement_id}")
def get_entitlement(entitlement_id: int):
    return TestService.get_entitlement(entitlement_id)

@app.get("/entitlements")
def get_entitlement(page: int = 1, page_size: int = 10):
    return TestService.get_entitlements_list(page, page_size)
