import os
from typing import Union
from fastapi import FastAPI, status
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

app = FastAPI()
app.mount("/static", StaticFiles(directory='static'), name='static')

@app.get("/")
def my_func():
    return FileResponse("index.html")

@app.get("/second")
def my_func2():
    return FileResponse("index2.html")

@app.post("/create")
def post_func(data):
    with open("postfile.txt", "w") as file:
        file.write(data)
    return status.HTTP_201_CREATED



@app.delete("/delete")
def delete_file():
    try:
        os.remove("postfile.txt")
        return {"message": "Файл удалён"}
    except FileNotFoundError:
        return {"error": "Файл не найден"}


@app.get("/read")
def read_file():
    try:
        with open("postfile.txt", "r") as file:
            return {"content": file.read()}
    except FileNotFoundError:
        return {"error": "Файл не найден"}
