from fastapi import FastAPI
from enum import Enum
from pydantic import BaseModel
from typing import List
import json
import os

app = FastAPI()

# ENUM MATERIAL
class Material(str, Enum):
    BRONCE = "bronce"
    PLATA = "plata"
    ORO = "oro"

# MODELO CABALLERO
class Caballero(BaseModel):
    id: int
    name: str
    material: Material
    attack: int
    constelation: str


archivo = "caballeros.json"

# cargar caballeros del archivo
def cargar_caballeros():
    if os.path.exists(archivo):
        with open(archivo, "r") as f:
            data = json.load(f)
            return [Caballero(**c) for c in data]
    return []

# guardar caballeros en archivo
def guardar_caballeros():
    with open(archivo, "w") as f:
        json.dump([c.dict() for c in caballeros], f, indent=4)


# base de datos
caballeros: List[Caballero] = cargar_caballeros()


# Mostrar todos los caballeros
@app.get("/caballeros")
def show_caballeros():
    return caballeros


# Mostrar un caballero
@app.get("/caballero/{id}")
def show_caballero(id: int):
    for c in caballeros:
        if c.id == id:
            return c
    return {"error": "Caballero no encontrado"}


# Crear caballero
@app.post("/caballero")
def create_caballero(caballero: Caballero):
    caballeros.append(caballero)
    guardar_caballeros()
    return {"mensaje": "Caballero creado", "caballero": caballero}


# Mostrar constelación
@app.get("/constelacion/{id}")
def show_constelation(id: int):
    for c in caballeros:
        if c.id == id:
            return {"constelacion": c.constelation}
    return {"error": "Caballero no encontrado"}


# Pelear caballeros
@app.get("/fight/{id1}/{id2}")
def fight_caballero(id1: int, id2: int):

    c1 = None
    c2 = None

    for c in caballeros:
        if c.id == id1:
            c1 = c
        if c.id == id2:
            c2 = c

    if not c1 or not c2:
        return {"error": "Caballero no encontrado"}

    if c1.attack > c2.attack:
        return {"ganador": c1.name}
    elif c2.attack > c1.attack:
        return {"ganador": c2.name}
    else:
        return {"resultado": "Empate"}


# Mostrar tu caballero
@app.get("/your_caballero/{name}")
def show_your_caballero(name: str):
    for c in caballeros:
        if c.name == name:
            return c
    return {"error": "Caballero no encontrado"}