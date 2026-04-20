from fastapi import FastAPI

app = FastAPI()

productos=[]

@app.get("/productos")
def listar_productos():
    return{"productos": productos}

@app.get("/productos")
def listar_productos():
    return{"productos": productos}

@app.post("/productos")
def agregar_productos(nombre:str):
    productos.append(nombre)
    return {"mensaje": "Producto actualizado", "producto": nombre}

@app.put("/productos/{id}")
def actualizar_productos(id: int, nombre: str):
    productos[id] = nombre
    return {"mensaje": "Producto actualizado", "producto": nombre}

@app.delete("/productos/{id}")
def eliminar_productos(id: int, nombre: str):
   
    return {"mensaje": "Producto actualizado", "producto": eliminado}

