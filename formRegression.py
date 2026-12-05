import streamlit as st
from joblib import load
import pandas as pd

# Cargar modelos de regresión entrenados
modelos = {
    "Linear Regression": load("Modelos_Reg/Linear Regression.joblib"),
    "Ridge Regression": load("Modelos_Reg/Ridge Regression.joblib"),
    "Random Forest Regressor": load("Modelos_Reg/Random Forest Regressor.joblib"),
}

st.markdown("""
<div class="hero-card">
    <h1>⚖️ Estimación de Peso Ideal</h1>
    <p>Ingresa tus datos para estimar el peso ideal de referencia (en kg) según cada modelo.</p>
</div>
""", unsafe_allow_html=True)

# Formulario en dos columnas dentro de un contenedor con borde
with st.container(border=True):
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Datos personales")
        nombre_u = st.text_input("Nombre (opcional)", "", key="nombre_reg")
        genero = st.selectbox("Género", ["Masculino", "Femenino"], key="genero_reg")
        edad = st.number_input("Edad (años)", min_value=15, max_value=90, value=26, key="edad_reg")
        talla_cm = st.number_input("Talla (cm)", min_value=140, max_value=210, value=165, key="talla_reg")

    with col2:
        st.subheader("Actividad física")
        actividad = st.number_input(
            "Nivel de actividad física (min/día)",
            min_value=0,
            max_value=180,
            value=30,
            key="actividad_reg"
        )
        pasos = st.number_input(
            "Pasos diarios",
            min_value=1000,
            max_value=25000,
            value=6000,
            step=100,
            key="pasos_reg"
        )

if st.button("Calcular peso ideal con los modelos", key="btn_reg"):
    # Columnas exactas usadas en el entrenamiento de 01. Regresion.ipynb
    input_data = pd.DataFrame({
        "Género": [genero],
        "Edad": [edad],
        "Talla (cm)": [talla_cm],
        "Nivel de actividad física": [actividad],
        "Pasos diarios": [pasos],
    })

    st.subheader("Resultados de la estimación")
    saludo = f"Estimado/a {nombre_u}," if nombre_u.strip() else "Resultados obtenidos:"
    st.write(f"{saludo} aquí tienes el peso ideal estimado por cada modelo:")

    cols = st.columns(len(modelos))
    resultados = []

    for col, (nombre_modelo, modelo) in zip(cols, modelos.items()):
        pred_kg = float(modelo.predict(input_data)[0])
        col.metric(label=nombre_modelo, value=f"{pred_kg:.1f} kg")
        resultados.append({
            "Modelo": nombre_modelo,
            "Peso ideal estimado (kg)": f"{pred_kg:.1f} kg"
        })

    df_resultado = pd.DataFrame(resultados)
    st.dataframe(df_resultado, use_container_width=True, hide_index=True)