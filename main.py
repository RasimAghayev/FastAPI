from typing import List
from fastapi import FastAPI,HTTPException
from models import Todo,Todo_Pydantic,TodoIn_Pydantic
from tortoise.contrib.fastapi import register_tortoise
from pydantic import BaseModel


# tortoise-orm removed HTTPNotFoundError in 0.24; same shape as its old model.
class HTTPNotFoundError(BaseModel):
    detail: str


class Message(BaseModel):
    message:str


app=FastAPI()

@app.get('/')
async def read_root():
    return {"hello":"world"}

@app.post('/todo', response_model=Todo_Pydantic)
async def create(todo: TodoIn_Pydantic):
    obj=await Todo.create(**todo.dict(exclude_unset=True))
    return await Todo_Pydantic.from_tortoise_orm(obj)

@app.get('/todo/{id}' , response_model=Todo_Pydantic , responses={404: {"model": HTTPNotFoundError } } )
async def get_one(id:int):
    return await Todo_Pydantic.from_queryset_single(Todo.get(id=id))

@app.put('/todo/{id}',response_model=Todo_Pydantic,responses={404:{"model":HTTPNotFoundError}})
async def update(id:int,todo:TodoIn_Pydantic):
    await Todo.filter(id=id).update(**todo.dict(exclude_unset=True))
    return await Todo_Pydantic.from_queryset_single(Todo.get(id=id))

@app.delete('/todo/{id}',response_model=Message,responses={404:{"model":HTTPNotFoundError}})
async def delete(id:int):
    delete_obj= await Todo.filter(id=id).delete()
    if not delete_obj:
        raise HTTPException(status=404,detail="This todo is not found")
    return Message(message="Successfully Deleted")



register_tortoise(
    app,
    db_url="sqlite://store.db",
    modules={'models':['models']},
    generate_schemas=True,
    add_exception_handlers=True
)