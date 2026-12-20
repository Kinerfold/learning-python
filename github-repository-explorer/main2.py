import json
from datetime import datetime
from typing import Annotated, Any

import requests
from fastapi import Body, Cookie, FastAPI, Header, Path, Query, Response
from fastapi.responses import JSONResponse, RedirectResponse
from pydantic import BaseModel, HttpUrl

url = 'https://api.github.com/search/repositories'

app = FastAPI()


class Repository(BaseModel):
    full_name: str
    language: str | None = None
    description: str | None = None
    html_url: HttpUrl
    stargazers_count: int
    forks_count: int


class RepositoryOut(BaseModel):
    items: list[Repository]


def load_search_history(): # ЗАГРУЖАЕТ ИСТОРИЮ запросов из файла json
    try:
        with open('search_history.json', 'r', encoding='utf-8') as file:
            return json.load(file)

    except FileNotFoundError:
        return False # возвращаем false, чтобы понимать, что функция сработала неправильно

    except (json.JSONDecodeError, OSError) as error:
        return {'ERROR': f'Не удалось прочитать историю: {error}'}

def save_search_history(query): # СОХРАНЯЕТ ИСТОРИЮ запросов в json файле
    try:
        with open('search_history.json', 'r', encoding='utf-8') as file:
            history = json.load(file)

    except FileNotFoundError:
        history = [] # если json файл не найден, мы создаём переменную с пустым список, чтобы потом не было ошибок при добавлении данных в переменную history

    except json.JSONDecodeError:
        history = []

    new_id = len(history) + 1

    history.append({
        'id': new_id,
        'query': query,
        'searched_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    })

    try:
        with open('search_history.json', 'w', encoding='utf-8') as file:
            json.dump(history, file, ensure_ascii=False, indent=4)

    except OSError as error:
        return {'ERROR': f'Не удалось сохранить историю: {error}'}


@app.get('/search/', response_model=RepositoryOut) # ПОИСК репозиториев
def search_repositories(query: Annotated[str, Query(min_length=1)]):
    try:
        response = requests.get(
            url,
            params={'q': query, 'per_page': 5},
            timeout=10
        )

        response.raise_for_status()

        save_search_history(query)

        return response.json()

    except requests.exceptions.RequestException as e:
        return {'ERROR': f'Ошибка запроса: {e}'}

    except (ValueError, KeyError) as e:
        return {'ERROR': f'Ошибка ответа: {e}'}


@app.get('/history/') # ПОКАЗ всей ИСТОРИИ запросов
def show_search_history():
    history = load_search_history()

    if not history:
        return {'ERROR': "История поиска пуста!"}

    return history


@app.get('/history/delete')  # УДАЛЯЕТ отдельный ЗАПРОС или же всю историю запросов
def delete_search_history(
    num: Annotated[int | None, Query(gt=0, openapi_examples={1, 2, 3})] = None,
    all: Annotated[str | None, Query(openapi_examples={'all': 'команда на очистку всей истории'})] = None):
    try:
        history = load_search_history()

        if not history:
            return {'ERROR': 'История поиска пуста!'}

        if num:
            deleted = history.pop(num - 1)
            # выделяем порядковый номер элемента
            # и присваиваем по нему id после того, как удалили элемент
            # пример: item['id'] = 2
            # если item['id'] будет 3, то мы присваиваем 2 и так с каждым словарём
            for index, item in enumerate(history, start=1):
                item['id'] = index

            with open('search_history.json', 'w', encoding='utf-8') as file:
                json.dump(history, file, ensure_ascii=False, indent=4)

            return {'message': f'Запрос {deleted['query']} удалён!'}

        elif all == 'all':
            history = [] # т.к. удаляем всю историю, создаём новую переменну и сохраняем данные через json.dump(history)

            with open('search_history.json', 'w', encoding='utf-8') as file:
                json.dump(history, file, ensure_ascii=False, indent=4)

            return {'message': 'История поиска очищена!'}
        else:
            return {'ERROR': 'Такого запроса нету!'}

    except ValueError:
        return {'ERROR': 'Нужно ввести целое число!'}

    except IndexError:
        return {'ERROR': 'Такого запроса нету!'}
