import streamlit as st

st.set_page_config(
    page_title="NutriPeso ML | Salud y Alimentación",
    page_icon="🥗",
    layout="wide",
)

st.markdown("""
<style>
    /* Fondo general y tipografía limpia */
    .stApp {
        background: linear-gradient(180deg, #0f172a 0%, #111827 100%);
    }

    /* Tarjeta de encabezado personalizada */
    .hero-card {
        background: linear-gradient(135deg, #134e4a 0%, #0f766e 100%);
        border: 1px solid rgba(94, 234, 212, 0.25);
        border-radius: 16px;
        padding: 20px 24px;
        margin-bottom: 20px;
        color: #f8fafc;
    }
    .hero-card h1 {
        margin: 0 0 6px 0;
        font-size: 1.8rem;
    }
    .hero-card p {
        margin: 0;
        color: #ccfbf1;
        font-size: 0.98rem;
    }

    /* Botones principales más llamativos */
    .stButton > button {
        background-color: #14b8a6;
        color: #042f2e;
        font-weight: 700;
        border: none;
        border-radius: 10px;
        padding: 0.6rem 1.2rem;
    }
    .stButton > button:hover {
        background-color: #2dd4bf;
        color: #042f2e;
    }
</style>
""", unsafe_allow_html=True)

pg = st.navigation([
    st.Page("formRegression.py", title="Peso Ideal", icon="⚖️"),
    st.Page("formclassifier.py", title="Hábitos y Subida de Peso", icon="🥗"),
])

pg.run()