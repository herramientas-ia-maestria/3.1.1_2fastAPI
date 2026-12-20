"""Pruebas locales con el modelo y vectorizador originales."""
import unittest

from fastapi.testclient import TestClient

from ejemplo01 import app as app_presentacion
from run import app


class TestPresentacion(unittest.TestCase):
    def test_datos_personales(self):
        with TestClient(app_presentacion) as cliente:
            respuesta = cliente.get(
                "/presentacion/datos/personales/Pedro/Pérez/10"
            )
            self.assertEqual(respuesta.status_code, 200)
            self.assertEqual(respuesta.json(), {
                "nombre": "Pedro", "apellido": "Pérez", "edad": 10
            })
            self.assertEqual(cliente.get(
                "/presentacion/datos/personales/Pedro/Pérez/abc"
            ).status_code, 422)


class TestClasificacion(unittest.TestCase):
    def test_servicio(self):
        with TestClient(app) as cliente:
            self.assertEqual(cliente.get("/").status_code, 200)
            self.assertEqual(cliente.get("/docs").status_code, 200)
            esquema = cliente.get("/openapi.json").json()
            self.assertIn("/predict/{mensaje}", esquema["paths"])
            self.assertIn("/predict", esquema["paths"])

            resultados_esperados = {
                "Excelente servicio, muchas gracias.": ["P"],
                "Estoy muy triste.": ["N"]
            }
            for mensaje, esperado in resultados_esperados.items():
                directa = app.state.clf.predict(
                    app.state.vector.transform([mensaje])
                ).tolist()
                self.assertEqual(directa, esperado)

                get = cliente.get(f"/predict/{mensaje}")
                post = cliente.post("/predict", json={"mensaje": mensaje})
                self.assertEqual(get.status_code, 200)
                self.assertEqual(post.status_code, 200)
                self.assertEqual(get.json(), {"prediction": directa})
                self.assertEqual(post.json(), get.json())

            self.assertEqual(cliente.post(
                "/predict", json={"mensaje": "   "}
            ).status_code, 422)
            self.assertEqual(cliente.post(
                "/predict", json={"mensaje": ""}
            ).status_code, 422)
            self.assertEqual(cliente.post(
                "/predict", json={"mensaje": 42}
            ).status_code, 422)
            self.assertEqual(cliente.post(
                "/predict", json={"mensaje": "x" * 1001}
            ).status_code, 422)
            self.assertEqual(cliente.post(
                "/predict", json={}
            ).status_code, 422)
            self.assertEqual(cliente.get("/predict/%20%20").status_code, 422)
            self.assertEqual(cliente.get(
                "/predict/" + "x" * 1001
            ).status_code, 422)


if __name__ == "__main__":
    unittest.main()
