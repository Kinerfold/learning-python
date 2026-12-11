from typing import Annotated, Any
from fastapi import FastAPI, Response, Header, Query, Path, Body, Cookie
from fastapi.responses import JSONResponse, RedirectResponse
from pydantic import BaseModel, Field, EmailStr

app = FastAPI()


products = [
    {"id": 1, "name": "Pizza", "price": 800},
    {"id": 2, "name": "Sushi", "price": 1200},
    {"id": 3, "name": "Burger", "price": 450},
    {"id": 4, "name": "Pasta", "price": 650},
    {"id": 5, "name": "Salad", "price": 300},
    {"id": 6, "name": "Steak", "price": 2000},
]


@app.get('/products')
def root(limit: Annotated[int, Query(ge=1, le=6)] = 2,
         offset: Annotated[int, Query(ge=0)] = 0):
    return products[offset:limit]