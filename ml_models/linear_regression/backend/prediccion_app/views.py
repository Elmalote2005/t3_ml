from django.shortcuts import render
from .api_service import verificar_api, predecir_precio

def formatear_moneda(valor):
    """Formatea el número como moneda colombiana"""
    try:
        return "{:,.0f}".format(valor)
    except:
        return valor

def inicio(request):
    api_activa = verificar_api()
    resultado = None
    error = None

    if request.method == "POST":
        metros_texto = request.POST.get("metros_cuadrados", "").strip()
        
        if not metros_texto:
            error = "Por favor ingresa un valor"
        else:
            try:
                metros = float(metros_texto)
                if metros <= 0:
                    error = "El valor debe ser mayor a cero"
                else:
                    respuesta = predecir_precio(metros)
                    if "error" in respuesta:
                        error = respuesta["error"]
                    else:
                        resultado = {
                            "metros_cuadrados": respuesta["metros_cuadrados"],
                            "precio_estimado": formatear_moneda(respuesta["precio_estimado"])
                        }
            except ValueError:
                error = "Ingresa un número válido"

    return render(request, "inicio.html", {
        "api_activa": api_activa,
        "resultado": resultado,
        "error": error
    })
