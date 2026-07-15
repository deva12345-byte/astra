from fastapi import FastAPI

from database import Base, engine
from routers.student import router as student_router
from routers.register import router as register_router
from routers import user_login

# എല്ലാ Tables-ഉം Create ചെയ്യും
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Astra API",
    version="1.0.0"
)

app.include_router(student_router)
app.include_router(register_router)
app.include_router(user_login.router)

@app.get("/")
def home():
    return {"message": "FastAPI is working!"}