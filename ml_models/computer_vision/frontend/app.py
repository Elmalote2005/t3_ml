import streamlit as st
import cv2
import numpy as np
from PIL import Image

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
    return cv2.CascadeClassifier("haarcascade_frontalface_default.xml")

face_cascade = load_cascade()

st.subheader("Captura y Detección")

imagen = st.camera_input("Toma una foto", key="camara")

if imagen is not None:
    img = Image.open(imagen)
    arr = np.array(img)
    
    gray = cv2.cvtColor(arr, cv2.COLOR_RGB2GRAY)
    rostros = face_cascade.detectMultiScale(gray, scaleFactor=1.05, minNeighbors=4, minSize=(50, 50))
    
    for x, y, w, h in rostros:
        cv2.rectangle(arr, (x, y), (x+w, y+h), (0, 255, 0), 3)
    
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
