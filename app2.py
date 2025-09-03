from typing import Union
from fastapi import Depends, FastAPI, HTTPException, Query, status
from fastapi.staticfiles import StaticFiles
from sqlmodel import select

from models import create_db_table, SessionDep, Hero


app = FastAPI()
app.mount("/static", StaticFiles(directory='static'), name='static')

@app.on_event("startup")
def on_startup():
    create_db_table()

@app.get("/hero/{hero_id}")
def my_func(hero_id: int, session: SessionDep):
    hero = session.get(Hero, hero_id)
    if not hero:
        raise HTTPException(status_code=404, detail="Hero not found")
    return hero

@app.post("/create")
def post_func(hero: Hero, session: SessionDep):
    session.add(hero)
    session.commit()
    session.refresh(hero)
    return hero