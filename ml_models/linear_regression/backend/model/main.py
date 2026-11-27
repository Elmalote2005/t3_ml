from fastapi import FastAPI, Query
from pydantic import BaseModel, Field, field_validator
import joblib
from pathlib import Path
import numpy as np

# Inicializar la aplicación
app = FastAPI(
    title="API de Predicción de Precios de Viviendas",
    version="1.0.0"
)

# Cargar el modelo entrenado
BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "linear_model.joblib"
model = joblib.load(MODEL_PATH)

# Definir el formato de entrada con validación
class DatosVivienda(BaseModel):
    metros_cuadrados: float = Field(
        gt=0,
        description="Superficie de la vivienda en metros cuadrados. Debe ser un valor mayor a 0.",
        example=100.0
    )
    
    @field_validator('metros_cuadrados')
    def debe_ser_positivo(cls, v):
        if v <= 0:
            raise ValueError("Los metros cuadrados deben ser mayores a 0")
        return v


@app.get("/health-check")
def health_check():
    return {
        "status": "OK",
        "message": "API de Predicción de Precios de Viviendas está en funcionamiento.",
        "model_loaded": True
    }


@app.get("/predecir")
def predecir_precio_query(
    metros_cuadrados: float = Query(
        gt=0,
        description="Superficie en metros cuadrados (valor mayor a 0)",
        example=100.0
    )
):
    """
    Predecir precio usando un parámetro en la URL
    Ejemplo: /predecir?metros_cuadrados=100
    """
    x = np.array([[metros_cuadrados]])
    prediccion = model.predict(x)[0]
    
    return {
        "metros_cuadrados": metros_cuadrados,
        "precio_estimado": round(prediccion, 2)
    }


@app.post("/predecir")
def predecir_precio(datos: DatosVivienda):
    """
    Predecir precio desde un cuerpo JSON
    {
      "metros_cuadrados": 100
    }
    """
    x = np.array([[datos.metros_cuadrados]])
    prediccion = model.predict(x)[0]
    
    return {
        "metros_cuadrados": datos.metros_cuadrados,
        "precio_estimado": round(prediccion, 2)
    }

