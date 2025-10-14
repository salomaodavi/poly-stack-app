from fastapi import FastAPI
from .database import engine, Base
from .routers import todos

Base.metadata.create_all(bind=engine)  # para dev rápido; em prod use alembic

app = FastAPI(title="Todo API")

app.include_router(todos.router)

@app.get("/")
def root():
    return {"message": "Todo API up"}
