from fastapi import FastAPI
from .database import Base, engine
from .routes import auth, employees

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Employee Management API")

app.include_router(auth.router)
app.include_router(employees.router)
