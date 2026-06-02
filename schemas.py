from pydantic import BaseModel

class ProductoCreate(BaseModel):
    nombre: str
    precio: float
    en_stock: bool
    categoria_id: int

class ProductoResponse(ProductoCreate):
    id: int
    
    class Config:
        from_attributes = True  # Actualizado para Pydantic V2


class CategoriaBase(BaseModel):
    nombre: str

# !!! AGREGAMOS ESTA CLASE QUE FALTA !!!
class CategoriaCreate(CategoriaBase):
    pass 

class CategoriaResponse(CategoriaBase):
    id: int

    class Config:
        from_attributes = True  # Actualizado para Pydantic V2