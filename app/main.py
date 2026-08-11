from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware  # <-- Importamos CORS
from app.database import crear_tabla
from app.routes import inventario, clientes

app = FastAPI()

# <-- Agregamos el "puente" CORS para que el frontend pueda entrar
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # El "*" significa "dejar entrar a cualquier frontend"
    allow_credentials=True,
    allow_methods=["*"], 
    allow_headers=["*"], 
)

crear_tabla()

app.include_router(inventario.router)
app.include_router(clientes.router)

@app.get("/")
def inicio():
    return {"mensaje": "Backend de panadería funcionando"}