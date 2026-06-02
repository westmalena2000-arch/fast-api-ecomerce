from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import crud, schemas
from database import get_db

app = FastAPI()

productos = []

@app.get("/productos", response_model=list[schemas.ProductoResponse])
def listar_productos(db:Session = Depends(get_db)):
    return crud.obtener_productos(db)

@app.post("/productos", response_model=list[schemas.ProductoCreate])
def agregar_productos(productos: schemas.ProductoCreate, db:Session = Depends(get_db)):
    return crud.crear_producto(db, productos)

@app.put("/productos/{id}", response_model=schemas.ProductoCreate)
def actualizar_productos(producto_id: int, datos: schemas.ProductoCreate, db: Session = Depends(get_db)):
    productos = crud.actualizar_producto(db, producto_id, datos)
    if not productos:
        raise HTTPException(status_code=484, detail="Producto no encontrado")
    return productos
@app.delete("/productos/{id}")
def eliminar_productos(producto_id: int, db:Session = Depends(get_db)):
    productos = crud.eliminar_producto(db, producto_id)

    if not productos:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return {"mensaje": "Producto eliminado"}


@app.post("/categorias", response_model=schemas.CategoriaResponse)
def crear_categoria(categoria: schemas.CategoriaBase, db: Session = Depends(get_db)):
    return crud.crear_categoria(db, categoria)

@app.get("/categorias", response_model=list[schemas.CategoriaResponse])
def listar_categoria(db: Session = Depends(get_db)):
    return crud.obtener_categoria(db)
