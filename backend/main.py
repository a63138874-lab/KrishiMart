from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="KrishiMart API",
    description="Direct Market Access for Farmers",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {
        "message": "KrishiMart Python Backend is Running",
        "status": "success"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }