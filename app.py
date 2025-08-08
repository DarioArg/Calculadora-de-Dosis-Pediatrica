import streamlit as st

st.set_page_config(page_title="Calculadora de Dosis Pediátrica", layout="centered")

st.title("🧪 Calculadora de Dosis Pediátrica")
st.markdown("Ingresa los datos del paciente para calcular la dosis del medicamento.")

# Entrada para peso
peso = st.number_input("Peso del paciente (kg)", min_value=0.0, step=0.1, format="%.2f")

# Opción para ingresar edad en meses o años
tipo_edad = st.radio("¿Cómo querés ingresar la edad?", ("Meses", "Años"))

if tipo_edad == "Meses":
    edad_meses = st.number_input("Edad del paciente (en meses)", min_value=0, step=1)
else:
    edad_anios = st.number_input("Edad del paciente (en años)", min_value=0, step=1)
    edad_meses = edad_anios * 12

# Lista de medicamentos con datos
medicamentos = {
    "Dipirona (mayores de 3 meses)": {
        "dosis_mg_kg": 10,
        "concentracion_mg_ml": 500,
        "restriccion_edad_meses": 3,
        "mostrar_gotas": False
    },
    "Diclofenac (mayores de 12 meses)": {
        "dosis_mg_kg": 1,
        "concentracion_mg_ml": 25,
        "restriccion_edad_meses": 12,
        "mostrar_gotas": False
    },
    "Betametasona (sin restricción)": {
        "dosis_mg_kg": 0.1,
        "concentracion_mg_ml": 0.5,
        "restriccion_edad_meses": 0,
        "mostrar_gotas": True,
        "mg_por_gota": 0.05
    },
    "Dexametasona (sin restricción)": {
        "dosis_mg_kg": 0.6,
        "concentracion_mg_ml": 4,
        "restriccion_edad_meses": 0,
        "mostrar_gotas": False
    },
    "Reliveran (mayores de 12 meses)": {
        "dosis_mg_kg": 0.1,
        "concentracion_mg_ml": 10,
        "restriccion_edad_meses": 12,
        "mostrar_gotas": False
    },
    "Difenhidramina Jarabe (mayores de 24 meses)": {
        "dosis_mg_kg": 1.25,
        "concentracion_mg_ml": 12.5,
        "restriccion_edad_meses": 24,
        "mostrar_gotas": False
    },
    "Difenhidramina Inyectable (mayores de 24 meses)": {
        "dosis_mg_kg": 1,
        "concentracion_mg_ml": 50,
        "restriccion_edad_meses": 24,
        "mostrar_gotas": False
    },
}

medicamento_seleccionado = st.selectbox("Selecciona el medicamento", list(medicamentos.keys()))

if st.button("Calcular dosis"):

    if peso <= 0:
        st.error("⚠️ Ingrese un peso válido.")
    else:
        datos = medicamentos[medicamento_seleccionado]
        dosis_mg_kg = datos["dosis_mg_kg"]
        concentracion = datos["concentracion_mg_ml"]
        edad_minima = datos["restriccion_edad_meses"]

        if edad_meses < edad_minima:
            st.error(f"🚫 Este medicamento está contraindicado en menores de {edad_minima} meses.")
        else:
            dosis_total_mg = dosis_mg_kg * peso
            volumen_ml = dosis_total_mg / concentracion

            st.markdown(f"### 💊 Dosis a administrar: **:green[{dosis_total_mg:.2f} mg]**")
            st.markdown(f"### 💉 Volumen a administrar: **:green[{volumen_ml:.2f} mL]**")

            if datos.get("mostrar_gotas"):
                mg_por_gota = datos["mg_por_gota"]
                gotas = dosis_total_mg / mg_por_gota
                st.markdown(f"### 💧 Equivalente en gotas: **:green[{gotas:.0f} gotas]**")
