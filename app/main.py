from contextlib import asynccontextmanager

from fastapi import FastAPI

from db.session import create_db_and_tables
from routers import services, cars, bookings, web
from starlette.middleware.sessions import SessionMiddleware
from config import SECRET_KEY

@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_db_and_tables()
    yield


app = FastAPI(title="Booking API", lifespan=lifespan)
app.add_middleware(SessionMiddleware, secret_key=SECRET_KEY)
app.include_router(cars.router, prefix='/api')
app.include_router(services.router, prefix='/api')
app.include_router(bookings.router, prefix='/api')
app.include_router(web.router)

