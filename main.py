from fastapi import FastAPI

# Create FastAPI app instance
app = FastAPI()

# Example route (API endpoint)
@app.get("/")
def read_root():
    return {"message": "Hello, FastAPI is running!"}

# Another route
@app.get("/items/{item_id}")
def read_item(item_id: int, q: str = None):
    return {"item_id": item_id, "query": q}
