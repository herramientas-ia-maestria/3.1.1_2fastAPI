from contextlib import asynccontextmanager
from pathlib import Path
import pickle

import joblib
import nltk
import sklearn
import uvicorn
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field


DIRECTORIO = Path(__file__).resolve().parent


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Los artefactos originales se serializaron con scikit-learn 0.24.2.
    if sklearn.__version__ != "0.24.2":
        raise RuntimeError(
            "Utilice el entorno de Python 3.9 y requirements.txt."
        )

    # El vectorizador original utiliza nltk.tokenize.word_tokenize.
    try:
        nltk.data.find("tokenizers/punkt_tab/english/")
    except LookupError as error:
        raise RuntimeError(
            "Ejecute: python -m nltk.downloader punkt_tab"
        ) from error

    # El modelo y el vectorizador se cargan una sola vez al iniciar.
    app.state.clf = joblib.load(DIRECTORIO / "model01.pkl")
    with (DIRECTORIO / "vector.pickel").open("rb") as archivo:
        app.state.vector = pickle.load(archivo)

    yield


app = FastAPI(
    title="Clasificación de texto con FastAPI",
    description="Servicio de inferencia del modelo de clasificación de texto.",
    version="1.0.0",
    lifespan=lifespan
)


class Mensaje(BaseModel):
    mensaje: str = Field(min_length=1, max_length=1000)


class Prediccion(BaseModel):
    prediction: list[str]


def predecir(mensaje: str):
    # Se valida el texto sin alterar el contenido que recibe el vectorizador.
    if not mensaje.strip() or len(mensaje) > 1000:
        raise HTTPException(
            status_code=422,
            detail="Ingrese un mensaje de 1 a 1000 caracteres no vacío."
        )

    m = app.state.vector.transform([mensaje])
    prediction = app.state.clf.predict(m)
    return {"prediction": prediction.tolist()}


@app.get("/")
def inicio():
    return {"mensaje": "Servicio de clasificación de texto disponible"}


@app.get("/predict/{mensaje}", response_model=Prediccion)
def predict(mensaje: str):
    return predecir(mensaje)


@app.post("/predict", response_model=Prediccion)
def predict_post(datos: Mensaje):
    return predecir(datos.mensaje)


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
