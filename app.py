from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy import create_engine, Integer, String, Float, Column
from sqlalchemy.orm import declarative_base, sessionmaker, Session

from pydantic import BaseModel
from typing import Optional, TypedDict, List, Literal

app = FastAPI(title="SQLAlchemy with FastAPI Project")

@app.get("/")
def root():
    return {"message": "Hello World"}

