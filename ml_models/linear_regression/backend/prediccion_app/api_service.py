import requests

API_BASE_URL = "http://127.0.0.1:8000"

def verificar_api():
    try:
        respuesta = requests.get(f"{API_BASE_URL}/health-check", timeout=5)
        return respuesta.status_code == 200
    except:
        return False

def predecir_precio(metros_cuadrados):
    url = f"{API_BASE_URL}/predecir"
    datos = {"metros_cuadrados": metros_cuadrados}
    try:
        respuesta = requests.post(url, json=datos, timeout=10)
        respuesta.raise_for_status()
        return respuesta.json()
    except requests.exceptions.ConnectionError:
        return {"error": "No conecta con la API. Verifica que esté encendida."}
    except Exception as e:
        return {"error": str(e)}
