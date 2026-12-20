from fastapi import FastAPI
import uvicorn

app = FastAPI(title="Ejemplo 1 - Presentación")


@app.get("/presentacion/datos/personales/{nombre}/{apellido}/{edad}")
def presentacion(nombre: str, apellido: str, edad: int):
    return {
        "nombre": nombre,
        "apellido": apellido,
        "edad": edad
    }


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
