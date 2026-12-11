class ModelName:
    users = [
        {
            'id': 1,
            'name': 'Alex',
            'age': 20
        },
        {
            'id': 2,
            'name': 'Max',
            'age': 25
        },
        {
            'id': 3,
            'name': 'John',
            'age': 30
        }
    ]


@app.get('/users')
async def get_users():
    return {'data': ModelName.users}


@app.get('/users/{user_id}')
async def get_user(user_id: int):
    for user in ModelName.users:
        if user['id'] == user_id:
            return {'user': user}

    return {'message': 'User not found'}


@app.get('/users/{user_id}/name')
async def get_user_name(user_id: int):
    for user in ModelName.users:
        if user['id'] == user_id:
            return {'name': user['name']}

    return {'message': 'User not found'}