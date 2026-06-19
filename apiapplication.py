from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def get_data():
    return {"message": "GET"}

@app.post("/")
def post_data():
    return {"message": "POST"}

@app.put("/")
def put_data():
    return {"message": "PUT"}

@app.patch("/")
def patch_data():
    return {"message": "PATCH"}

@app.delete("/")
def delete_data():
    return {"message": "DELETE"}

