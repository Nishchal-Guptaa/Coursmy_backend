from fastapi import FastAPI
from .routers import auth, courses, modules, lessons

app = FastAPI(title="Coursmy Backend")

app.include_router(auth.router)
app.include_router(courses.router)
app.include_router(modules.router)
app.include_router(lessons.router)


