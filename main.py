from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from router import ejercicio1
from router import ejercicio2
# From router

app = FastAPI()

origin = ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins = origin,
    allow_methods = ["*"],
    allow_headers = ["*"]
)

@app.get("/")
async def root():
    return {"msg" : "Servidor"}

app.include_router(ejercicio1.router)
app.include_router(ejercicio2.router)