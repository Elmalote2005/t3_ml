# Proyectos Básicos de Machine Learning

**Estudiante:** Santiago Avendaño Zapata
**Ficha:** 3494620 — Ambiente 703
**Programa:** Análisis y Desarrollo de Software — SENA

---

## Resumen de Proyectos

Tabla

| N° | Proyecto | Carpeta | Enlace de Despliegue | Estado |
| --- | --- | --- | --- | --- |
| 1 | Tasador de Viviendas — Regresión Lineal | `ml_models/linear_regression` | Interfaz Web: [https://t3-g36p6uj8u-adso22.vercel.app/](https://t3-g36p6uj8u-adso22.vercel.app/)API Backend: [https://linear-regression-bsnl.onrender.com](https://linear-regression-bsnl.onrender.com) | Desplegado |
| 2 | Diagnóstico Clínico — Bosques Aleatorios | `ml_models/random_forest` | Interfaz Web: [https://pvwy8muo4qwz5mxsfakcbf.streamlit.app/](https://pvwy8muo4qwz5mxsfakcbf.streamlit.app/) | Desplegado |
| 3 | Detección Facial — Visión por Computador | `ml_models/computer_vision` | Interfaz Web: [https://pvwy8muo4qwz5mxsfakcbf.streamlit.app/](https://pvwy8muo4qwz5mxsfakcbf.streamlit.app/) | Desplegado en Streamlit Cloud |
| 4 | Asistente Virtual — Chatbot de Telegram | `ml_models/chatbot` | Bot en Telegram: [https://t.me/ADSO_Chat_bot](https://t.me/ADSO_Chat_bot) | Funcionando |

---

## Proyecto 1: Tasador de Viviendas — Regresión Lineal

**Carpeta:** `ml_models/linear_regression`

Estimación de precios de viviendas mediante un modelo de Regresión Lineal entrenado con datos inmobiliarios.

- Interfaz Web (Django): [https://t3-g36p6uj8u-adso22.vercel.app/](https://t3-g36p6uj8u-adso22.vercel.app/)
- API Backend (FastAPI): [https://linear-regression-bsnl.onrender.com](https://linear-regression-bsnl.onrender.com)
- Documentación de la API: [https://linear-regression-bsnl.onrender.com/docs](https://linear-regression-bsnl.onrender.com/docs)

---

## Proyecto 2: Diagnóstico Clínico — Bosques Aleatorios

**Carpeta:** `ml_models/random_forest`

Sistema de apoyo educativo al diagnóstico utilizando el algoritmo de Bosques Aleatorios.

- Interfaz Web (Streamlit): [https://pvwy8muo4qwz5mxsfakcbf.streamlit.app/](https://pvwy8muo4qwz5mxsfakcbf.streamlit.app/)

---

## Proyecto 3: Detección Facial — Visión por Computador

**Carpeta:** `ml_models/computer_vision`

Detección de rostros en imágenes utilizando OpenCV y clasificadores en cascada de Haar.

- Archivo de ejecución local: `detector.py`
- Archivo del modelo: `haarcascade_frontalface_default.xml`
- Imagen de prueba: `rostros.jpg`
- Interfaz Web: [https://pvwy8muo4qwz5mxsfakcbf.streamlit.app/](https://pvwy8muo4qwz5mxsfakcbf.streamlit.app/)

### Nota sobre el despliegue

Este proyecto no pudo ser desplegado inicialmente en Vercel debido a que la librería OpenCV requiere bibliotecas del sistema operativo que no están disponibles en el entorno de construcción de esa plataforma. Como solución alternativa, la aplicación fue desplegada exitosamente en Streamlit Cloud, plataforma que cuenta con el soporte completo de las dependencias del sistema necesarias para su funcionamiento. El código es funcional y cumple con los requisitos del proyecto; la limitación fue exclusivamente del entorno de alojamiento.

---

## Proyecto 4: Asistente Virtual — Chatbot de Telegram

**Carpeta:** `ml_models/chatbot`

Bot interactivo que brinda información sobre los proyectos desarrollados en el programa ADSO.

- Enlace del bot: [https://t.me/ADSO_Chat_bot](https://t.me/ADSO_Chat_bot)
- Comandos disponibles: `/start`, `/help`, `/proyectos`, `/info`

---

**Fecha de entrega:** 02 de diciembre de 2026

---

### Nota importante

Se realizaron múltiples commits durante el desarrollo y configuración de estos proyectos. Cada cambio fue necesario para ajustar rutas, corregir configuraciones de entorno y resolver problemas específicos de cada plataforma de despliegue. Reconozco que el historial de cambios es extenso y agradezco la comprensión. Estoy dispuesto a realizar cualquier actividad de refuerzo que sea necesaria y respeto completamente las observaciones realizadas.

Trabajo realizado con dedicación y compromiso.
