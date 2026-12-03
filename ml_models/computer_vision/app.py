import streamlit as st
import cv2
import numpy as np
from PIL import Image
import os

st.set_page_config(page_title="Detector de Rostros", layout="centered")

st.markdown("""
    <style>
    .header {
        text-align: center;
        background: #1e3a5f;
        padding: 1.5rem;
        border-radius: 8px;
        color: white;
        margin-bottom: 1.5rem;
    }
    .counter-box {
        background: #f1f5f9;
        padding: 1.5rem;
        border-radius: 8px;
        text-align: center;
        border-left: 4px solid #2563eb;
        margin: 1rem 0;
    }
    .counter-number {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1e40af;
    }
    .footer {
        text-align: center;
        color: #64748b;
        font-size: 0.85rem;
        margin-top: 2rem;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown("""
    <div class="header">
        <h1>Detector de Rostros</h1>
        <p>Vision Artificial — SENA ADSO</p>
    </div>
""", unsafe_allow_html=True)

@st.cache_resource
def load_cascade():
    # Obtener la ruta absoluta del directorio actual
    current_dir = os.path.dirname(os.path.abspath(__file__))
    cascade_path = os.path.join(current_dir, "frontend", "haarcascade_frontalface_default.xml")
    
    # Mostrar informacion para saber exactamente que pasa
    st.write("Buscando en:", cascade_path)
    st.write("¿Archivo existe?", os.path.exists(cascade_path))
    
    if not os.path.exists(cascade_path):
        st.error("No se encontro el archivo del modelo")
        return None
    
    classifier = cv2.CascadeClassifier(cascade_path)
    
    if classifier.empty():
        st.error("El clasificador esta vacio — archivo no se pudo leer")
        return None
    
    st.success("Modelo cargado correctamente")
    return classifier

face_cascade = load_cascade()

if face_cascade is None or face_cascade.empty():
    st.stop()

st.subheader("Captura y Deteccion")

imagen = st.camera_input("Toma una foto", key="camara")

if imagen is not None:
    img = Image.open(imagen)
    arr = np.array(img)
    
    gray = cv2.cvtColor(arr, cv2.COLOR_RGB2GRAY)
    rostros = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(50, 50)
    )
    
    for x, y, w, h in rostros:
        cv2.rectangle(arr, (x, y), (x + w, y + h), (0, 255, 0), 3)
    
    st.image(arr, caption="Resultado", use_column_width=True)
    
    st.markdown(f"""
    <div class="counter-box">
        <p>Rostros detectados</p>
        <div class="counter-number">{len(rostros)}</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("""
<div class="footer">
    <p>SENA — Servicio Nacional de Aprendizaje | ADSO — Analisis y Desarrollo de Software</p>
</div>
""", unsafe_allow_html=True)

