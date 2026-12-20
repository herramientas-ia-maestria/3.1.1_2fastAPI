# 3.1.1_2fastAPI

**Herramientas para Inteligencia Artificial — Semana 5**

Estimado maestrante, continúe el estudio de los servicios web con FastAPI. El segundo ejemplo consume el mismo modelo de clasificación de texto utilizado en [3.1.1_2flask](https://github.com/herramientas-ia-maestria/3.1.1_2flask); no se requiere entrenarlo de nuevo.

## 1. Acceso y configuración

Acceda al [repositorio](https://github.com/herramientas-ia-maestria/3.1.1_2fastAPI), seleccione **Fork** y clone su copia. Sustituya `SU_USUARIO` por su nombre de usuario de GitHub.

```bash
git clone https://github.com/SU_USUARIO/3.1.1_2fastAPI.git
cd 3.1.1_2fastAPI
```

**Importante:** los artefactos del ejemplo 2 se serializaron con scikit-learn 0.24.2. Utilice Python 3.9 en un entorno virtual exclusivo. Esta versión de Python ya finalizó su soporte y se conserva únicamente para reproducir esta práctica local; no es una recomendación de despliegue en producción. Mantenga el intérprete actual de los demás ejercicios del módulo.

En GNU/Linux o macOS, si dispone de Python 3.9:

```bash
python3.9 -m venv .venv
source .venv/bin/activate
```

En Windows PowerShell:

```powershell
py -3.9 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Si dispone del gestor `uv` y no tiene el intérprete, una alternativa es ejecutar `uv python install 3.9` y `uv venv --python 3.9 .venv`, y activar el entorno como se indicó.

```bash
python --version
python -m pip install -r requirements.txt
python -m nltk.downloader punkt_tab
```

El vectorizador usa el tokenizador `word_tokenize` de NLTK y necesita el recurso `punkt_tab`. No se requiere descargar el corpus de stopwords: el vectorizador ya contiene sus palabras excluidas.

## 2. Ejemplo 1: parámetros de ruta

```bash
python ejemplo01.py
```

Acceda a <http://127.0.0.1:8000/presentacion/datos/personales/Pedro/P%C3%A9rez/10>.

Respuesta:

```json
{"nombre":"Pedro","apellido":"Pérez","edad":10}
```

Observe la validación de `edad` al reemplazar 10 por `abc`. Detenga la aplicación (Ctrl+C) antes de ejecutar el ejemplo 2.

## 3. Ejemplo 2: consumo del modelo

```bash
python run.py
```

También puede iniciarlo con:

```bash
python -m uvicorn run:app --host 127.0.0.1 --port 8000
```

### GET: mensaje como parámetro de ruta

Acceda a <http://127.0.0.1:8000/predict/Excelente%20buen%20trabajo>.

```json
{"prediction":["P"]}
```

### POST: mensaje en el cuerpo JSON

Abra <http://127.0.0.1:8000/docs>, expanda **POST /predict**, seleccione **Try it out** e ingrese:

```json
{"mensaje":"Debe mejorar"}
```

Seleccione **Execute**. Se obtiene:

```json
{"prediction":["N"]}
```

También puede utilizar curl desde GNU/Linux/macOS:

```bash
curl -X POST 'http://127.0.0.1:8000/predict' \
  -H 'Content-Type: application/json' \
  -d '{"mensaje":"Excelente buen trabajo"}'
```

La respuesta es la clasificación inferida por el modelo, no una evaluación de su exactitud.

En <http://127.0.0.1:8000/redoc> se presenta una vista alternativa de la documentación. El esquema OpenAPI está disponible en <http://127.0.0.1:8000/openapi.json>.

## 4. Archivos

| Archivo | Función |
|---|---|
| `ejemplo01.py` | Servicio introductorio: datos personales y tipos. |
| `run.py` | Servicio de predicción con GET y POST. |
| `model01.pkl` | Clasificador LinearSVC preentrenado del repositorio Flask. |
| `vector.pickel` | CountVectorizer ajustado utilizado por el clasificador. |
| `requirements.txt` | Dependencias de ejecución. |
| `requirements-dev.txt` y `test_api.py` | Dependencias y pruebas opcionales. |

Los dos artefactos binarios se conservaron exactamente como están en la revisión [7c51d39](https://github.com/herramientas-ia-maestria/3.1.1_2flask/tree/7c51d39080e4ae2646d6bcf15ba026882100cd74). No se volvió a entrenar ni a vectorizar el corpus. El archivo `vector.pickel` mantiene su nombre original.

**Seguridad y compatibilidad.** Los archivos pickle/joblib solo deben cargarse si provienen de una fuente confiable. El servicio comprueba la versión de scikit-learn antes de cargar los artefactos. El servidor escucha en 127.0.0.1 y se destina a la práctica local. Para un despliegue real se requiere reentrenamiento y validación con una versión de Python y dependencias mantenidas, además de controles de acceso, HTTPS y monitoreo.

## 5. Pruebas opcionales

```bash
python -m pip install -r requirements-dev.txt
python -m unittest -v test_api
```

Se verifican las rutas, los mensajes de entrada, los estados HTTP, la documentación y la equivalencia entre GET, POST y la predicción directa. Las pruebas no miden el rendimiento ni la calidad predictiva del modelo.

## Referencias

- [FastAPI: primeros pasos](https://fastapi.tiangolo.com/es/tutorial/first-steps/)
- [FastAPI: cuerpo de una solicitud](https://fastapi.tiangolo.com/tutorial/body/)
- [FastAPI: eventos de lifespan](https://fastapi.tiangolo.com/es/advanced/events/)
- [Scikit-learn: persistencia de modelos](https://scikit-learn.org/stable/model_persistence.html)
- [NLTK: instalar datos](https://www.nltk.org/data.html)
- [Python: estado de las versiones](https://devguide.python.org/versions/)
