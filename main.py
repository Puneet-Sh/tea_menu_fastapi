from fastapi import FastAPI, HTTPException, Query
from models import MenuItem,MenuResponse
from data import menu_items

app = FastAPI(
    title="Tea_Menu API by Puneet Sharma",
    description="Read-only for mobile app and KIOSK displays."
)


@app.get("/")
def root():
    return {
        "message":"Welcome to Tea_Menu API by Puneet Sharma."
    }

@app.get("/menu", response_model=MenuResponse)
def get_menu(category:str|None = Query(None,description="Filter by chai,snacks or combos")):
    if category:
        filtered=[item for item in menu_items if item["category"]==category.lower()]
        if not filtered:
            raise HTTPException(status_code=404, detail=f"No itme found in category:{category}")
        return MenuResponse(count=len(filtered),items=filtered)

    return MenuResponse(count=len(menu_items), items=menu_items)


@app.get("/menu/{item_id}", response_model=MenuItem)
def get_item(item_id: int):
    for item in menu_items:
        if item["id"] == item_id:
            return item
    raise HTTPException(status_code=404, detail=f"Menu item with id:{item_id} not found!!")




