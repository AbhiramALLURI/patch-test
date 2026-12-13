from fastapi import FastAPI

app = FastAPI()

ITEMS = list(range(1, 151))


@app.get("/items")
def list_items(page_size: int = 20) -> dict[str, list[int]]:
    return {"items": ITEMS[:page_size]}
