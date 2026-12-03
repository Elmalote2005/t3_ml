import os
import requests
from django.shortcuts import render

# URL del backend en Render
API_URL = os.getenv("API_URL", "https://linear-regression-bsnl.onrender.com")

def index(request):
    resultado = None
    error = None
    
    if request.method == "POST":
        metros = request.POST.get("metros_cuadrados")
        try:
            respuesta = requests.post(
                f"{API_URL}/predecir",
                json={"metros_cuadrados": float(metros)},
                timeout=10
            )
            if respuesta.status_code == 200:
                resultado = respuesta.json()
        except Exception as e:
            error = f"Error: {str(e)}"
    
    return render(request, "index.html", {"resultado": resultado, "error": error})

