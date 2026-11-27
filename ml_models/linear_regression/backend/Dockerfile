# Imagen base de Python
FROM python:3.10-slim

# Establecer directorio de trabajo
WORKDIR /backend

# Copiar e instalar dependencias
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar todo el código al contenedor
COPY . .

# Ejecutar el entrenamiento del modelo
RUN python train.py

# Exponer el puerto
EXPOSE 8000

# Comando para iniciar la API
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
