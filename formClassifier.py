import streamlit as st
from joblib import load
import pandas as pd

# Cargar modelos de clasificación entrenados
modelos = {
    "Logistic Regression": load("Modelos/Logistic Regression.joblib"),
    "Decision Tree Classifier": load("Modelos/Decision Tree Classifier.joblib"),
    "SVC": load("Modelos/SVC.joblib"),
}

st.markdown("""
<div class="hero-card">
    <h1>🥗 Identificación del Factor de Subida de Peso</h1>
    <p>Completa tus datos y hábitos de alimentación para detectar qué influye más en la subida de peso.</p>
</div>
""", unsafe_allow_html=True)

# Formulario organizado en dos columnas dentro de un contenedor
with st.container(border=True):
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Datos generales y actividad")
        nombre_u = st.text_input("Nombre", "", key="nombre_clf")
        genero = st.selectbox("Género", ["Masculino", "Femenino"], key="genero_clf")
        edad = st.number_input("Edad", min_value=18, max_value=100, value=29, key="edad_clf")
        talla_cm = st.number_input("Talla (cm)", min_value=140, max_value=210, value=170, key="talla_clf")
        peso_actual = st.number_input(
            "Peso actual (kg)",
            min_value=35.0,
            max_value=200.0,
            value=75.0,
            step=0.5,
            key="peso_act_clf"
        )
        actividad = st.number_input(
            "Nivel de actividad física (min/día)",
            min_value=0,
            max_value=180,
            value=25,
            key="actividad_clf"
        )
        pasos = st.number_input(
            "Pasos diarios",
            min_value=1000,
            max_value=25000,
            value=5000,
            step=100,
            key="pasos_clf"
        )

    with col2:
        st.subheader("Hábitos de comida")
        tipo_comida = st.selectbox(
            "Tipo de comida frecuente",
            [
                "Comida casera balanceada",
                "Comida rápida y frituras",
                "Harinas refinadas y dulces",
                "Alta en proteínas y verduras",
                "Porciones grandes y cenas tardías",
            ],
            key="tipo_comida_clf"
        )
        frec_frituras = st.number_input(
            "Frecuencia de frituras por semana",
            min_value=0,
            max_value=21,
            value=3,
            key="frituras_clf"
        )
        frec_azucares = st.number_input(
            "Frecuencia de azúcares / dulces / bebidas azucaradas por semana",
            min_value=0,
            max_value=21,
            value=3,
            key="azucares_clf"
        )
        consumo_verduras = st.selectbox(
            "Consumo de verduras",
            ["Bajo", "Medio", "Alto"],
            key="verduras_clf"
        )
        calorias_diarias = st.number_input(
            "Calorías diarias aproximadas (kcal)",
            min_value=1000,
            max_value=5000,
            value=2400,
            step=50,
            key="calorias_clf"
        )

if st.button("Analizar factor de subida de peso", key="btn_clf"):
    input_data = pd.DataFrame({
        "Género": [genero],
        "Edad": [edad],
        "Talla (cm)": [talla_cm],
        "Peso actual (kg)": [peso_actual],
        "Nivel de actividad física": [actividad],
        "Pasos diarios": [pasos],
        "Tipo de comida frecuente": [tipo_comida],
        "Frecuencia frituras (sem)": [frec_frituras],
        "Frecuencia azúcares (sem)": [frec_azucares],
        "Consumo de verduras": [consumo_verduras],
        "Calorías diarias": [calorias_diarias],
    })

    st.subheader("Resultados de la clasificación")
    saludo = f"Estimado/a {nombre_u.strip()}," if nombre_u.strip() else "Resultados obtenidos:"
    st.write(f"{saludo} esto es lo que predice cada modelo:")

    cols = st.columns(len(modelos))
    resultados = []

    for col, (nombre_modelo, modelo) in zip(cols, modelos.items()):
        pred = str(modelo.predict(input_data)[0])
        col.metric(label=nombre_modelo, value=pred)
        resultados.append({
            "Modelo": nombre_modelo,
            "Factor de subida de peso": pred
        })

    df_resultado = pd.DataFrame(resultados)
    st.dataframe(df_resultado, use_container_width=True, hide_index=True)