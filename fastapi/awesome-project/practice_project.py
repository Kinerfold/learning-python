from fastapi import FastAPI, Query, Path, Body, Cookie, Response
from pydantic import BaseModel, Field, HttpUrl
from typing import Annotated, Literal, Any

app = FastAPI()


tasks = [
    {
        "id": 1,
        "title": "Изучить FastAPI",
        "description": "Пройти основные разделы документации",
        "completed": False,
        "priority": 3,
        "tags": ["python", "fastapi"]
    },
    {
        "id": 2,
        "title": "Изучить SQL",
        "description": "Повторить JOIN и GROUP BY",
        "completed": True,
        "priority": 2,
        "tags": ["sql", "database"]
    },
    {
        "id": 3,
        "title": "Создать проект",
        "description": "Разработать небольшое API",
        "completed": False,
        "priority": 5,
        "tags": ["python", "project"]
    },
    {
        "id": 4,
        "title": "Изучить Git",
        "description": "Повторить основные команды",
        "completed": False,
        "priority": 1,
        "tags": ["git"]
    }
]


class TaskCreate(BaseModel):
    title: str = Field(min_length=3)
    description: str | None
    completed: bool = False
    priority: int = Field(ge=1, le=5)
    tags: list[str] = []


class TaskResponse(BaseModel):
    id: int
    title: str
    description: str | None
    completed: bool
    priority: int
    tags: list[str]
    

@app.get('/tasks/')
def all_tasks(skip: Annotated[int, Query(ge=0)] = 0,
              limit: Annotated[int, Query(ge=1, le=50)] = 10,
              completed: Annotated[bool | None, Query()] = None,
              priority: Annotated[int | None, Query()] = None,
              q: Annotated[str | None, Query(min_length=2)] = None):
    
    return tasks[skip: skip + limit]


@app.post('/tasks/', response_model=TaskResponse) # задаём в декораторе TaskResponse, чтобы ответить клиенту о сделанных данных
def create_task(task: TaskCreate): # TaskCreate предназначен для создания задачи
    if not tasks:
        return {'error': 'Список tasks пуст!'}

    new_id = len(tasks) + 1
        
    new_task = {
        "id": new_id,
        "title": task.title,
        "description": task.description,
        "completed": task.completed,
        "priority": task.priority,
        "tags": task.tags
    }
        
    tasks.append(new_task)
        
    return new_task        
    

@app.get('/tasks/completed/')
def tasks_completed():
    for j in tasks:
        if j['completed'] == True:
            return j
    
    return {'error': 'Нету выполненных задач!'}


@app.get('/tasks/{task_id}/')
def get_tasks_id(task_id: Annotated[int, Path(gt=0)]):
    for j in tasks:
        if j['id'] == task_id:
            return j
    
    return {'error': 'Такого id не существует!'}


@app.put('/task/{task_id}', response_model=TaskResponse)
def update_task(task_id: Annotated[int, Path()],
                task: TaskCreate):
    for j in tasks:
        if j['id'] == task_id:
            j['title'] = task.title
            j['description'] = task.description
            j['completed'] = task.completed
            j['priority'] = task.priority
            j['tags'] = task.tags
            
            return j
    
    return {'error': 'Такой задачи нет!'}


@app.patch('/tasks/{task_id}/priority/')
def priority_change(task_id: Annotated[int, Path()],
                    priority: Annotated[int, Body()],
                    comment: Annotated[str | None, Query()] = None):
    
    for j in tasks:
        if j['id'] == task_id:
            j['priority'] = priority
            
            return j
        
    return {'error': 'Такой задачи нет!'}


@app.delete('/tasks/{task_id}/')
def delete_task(task_id: Annotated[int, Path()]):
    for j in tasks:
        if j['id'] == task_id:
            tasks.remove(j)
            
            return {'Задача удалена!'}
    
    return {'error': 'Такой задачи нет!'}