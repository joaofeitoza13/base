from http import HTTPStatus

from fastapi import FastAPI

from src.cache import init_redis, close_redis
from src.routers import auth, todos, users
from src.schemas import Message



async def lifespan(app: FastAPI):
    await init_redis()
    yield
    await close_redis()

app = FastAPI(lifespan=lifespan)

app.include_router(users.router)
app.include_router(auth.router)
app.include_router(todos.router)


@app.get('/', status_code=HTTPStatus.OK, response_model=Message)
def read_root():
    return {'message': 'Olá Mundo!'}
