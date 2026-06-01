from database import engine, Base
from models import * # O tus modelos

Base.metadata.create_all(bind=engine)
print("Tablas creadas correctamente")