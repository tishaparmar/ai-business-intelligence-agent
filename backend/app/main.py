from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine, Base
from app.routers import sales, expenses
import app.models  # VERY IMPORTANT (register models)

app = FastAPI(title="AI Business Agent API")


# Create tables
Base.metadata.create_all(bind=engine)


# CORS (frontend connection)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # restrict later
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(sales.router)
app.include_router(expenses.router)


@app.get("/health")
def health_check():
    return {"status": "ok"}