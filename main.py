from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Notificacion(BaseModel):
    email: str
    producto: str

@app.get("/")
def inicio():
    return {
        "mensaje": "Microservicio de notificaciones funcionando correctamente"
    }

@app.post("/notify")
def enviar_notificacion(notificacion: Notificacion):
    print(f"Notificación enviada a {notificacion.email} por la compra de {notificacion.producto}")

    return {
        "status": "Notificación enviada correctamente",
        "email": notificacion.email,
        "producto": notificacion.producto
    }