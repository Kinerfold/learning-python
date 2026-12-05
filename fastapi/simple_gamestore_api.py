from typing import Annotated, Any
from fastapi import FastAPI, Response, Header, Query, Path, Body, Cookie
from fastapi.responses import JSONResponse, RedirectResponse
from pydantic import BaseModel, Field, EmailStr

app = FastAPI()


games = [
    {
        "id": 1,
        "title": "Cyberpunk 2077",
        "price": 1999,
        "genre": "RPG",
        "available": True,
        "secret_key": "cyber_123"
    },
    {
        "id": 2,
        "title": "Minecraft",
        "price": 1500,
        "genre": "Sandbox",
        "available": True,
        "secret_key": "mine_456"
    },
    {
        "id": 3,
        "title": "The Witcher 3",
        "price": 999,
        "genre": "RPG",
        "available": False,
        "secret_key": "witch_789"
    }
]



class GameResponse(BaseModel):
    id: int
    title: str
    price: int
    genre: str
    available: bool
    
    
class GameCreate(BaseModel):
    title: str
    price: int
    genre: str


class GameShort(BaseModel):
    id: int
    title: str


class GameBase(BaseModel):
    id: int
    title: str
    price: int
    genre: str


class GameInternal(GameBase):
    secret_key: str


class GameDetails(BaseModel):
    title: str
    description: str | None = None
    price: int
    discount: int = 0
    tags: list[str] = []


@app.get('/games/', response_model=list[GameResponse])
def all_games() -> list[GameResponse]:
    return games


@app.post('/games/', response_model=GameResponse)
def create_game(game: GameCreate) -> GameResponse:
    new_id = len(games) + 1
    
    new_game = {
            'id': new_id,
            'title': game.title,
            'price': game.price,
            'genre': game.genre,
            'available': True
        }
    
    games.append(new_game)
    
    return new_game


@app.get('/games/first/')
def first_game() -> list[GameResponse]:
    return games


# response_model продолжает проверять и фильтровать данные
@app.get('/games/second/', response_model=list[GameResponse])
def second_game() -> Any:
    return games

# окажутся id, title
# потому что мы фильтруем по response_model=GameShort
# приоритет имеет GameShort
@app.get('/games/short/', response_model=GameShort)
def short_game() -> GameResponse:
    for j in games:
        return j    


@app.get('/games/one/{game_id}', response_model=GameBase)
def get_one_game(game_id: Annotated[int, Path()]) -> GameInternal:
    for j in games:
        if j['id'] == game_id:
            return j

    return {'error': 'Такого id по игре не существует!'}


@app.get('/games/{game_id}/include', response_model=GameResponse, response_model_include={'id', 'title', 'price'})
def include_games(game_id: Annotated[int, Path()]) -> GameResponse:
    for j in games:
        if j['id'] == game_id:
            return j
    
    return {'error': 'Такого id по игре не существует!'}


@app.get('/games/{game_id}/exclude', response_model=GameResponse, response_model_exclude={'genre', 'available'})
def exclude_games(game_id: Annotated[int, Path()]) -> GameResponse:
    for j in games:
        if j['id'] == game_id:
            return j
    
    return {'error': 'Такого id по игре не существует!'}


@app.get('/games/{game_id}/public/', response_model=GameResponse, response_model_exclude='available')
def public_game(game_id: Annotated[int, Path()]) -> GameResponse:
    for j in games:
        if j['id'] == game_id:
            return j
    
    return {'error': 'Такого id по игре не существует!'}


@app.get('/games/{game_id}/basic', response_model=GameResponse, response_model_include={'id', 'title'})
def basic_game(game_id: Annotated[int, Path()]) -> GameResponse:
    for j in games:
        if j['id'] == game_id:
            return j
    
    return {'error': 'Такого id по игре не существует!'}


@app.get('/details/{game_name}/normal/', response_model=GameDetails)
def normal_game(game_name: Annotated[str, Path()]) -> GameDetails:
    for j in games:
        if j['title'] == game_name:
            return j

    return {'error': 'Такого названия игры не существует!'}


@app.get('/details/{game_name}/filtered/', response_model=GameDetails, response_model_exclude_unset=True)
def filtered(game_name: Annotated[str, Path()]) -> GameDetails:
    for j in games:
        if j['title'] == game_name:
            return j

    return {'error': 'Такого названия игры не существует!'}


@app.get('/games/{game_id}', response_model=GameResponse)
def search_game_id(game_id: Annotated[int, Path()]) -> GameResponse:
    for j in games:
        if j['id'] == game_id:
            return j
    
    return {'error': 'Такого id по игре не существует!'}
