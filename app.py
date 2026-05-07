
import streamlit as st
import pandas as pd
import joblib

# Cargar modelo
modelo = joblib.load('modelo_hospitalizacion.pkl')

st.title("Predicción de Días de Hospitalización")

# =========================
# Entradas del usuario
# =========================

edad_anios = st.number_input("Edad", min_value=0, max_value=110, value=45)

via_ingreso = st.selectbox("Vía de ingreso", [1,2,3,4])

causa_externa = st.selectbox(
    "Causa externa",
    ['2','5','7','8','10','11','13','14','15','Otros']
)

tipo_usuario = st.selectbox(
    "Tipo de usuario",
    ['1','2','3','4','5','Otros']
)

sexo = st.selectbox("Sexo", ['F','M'])

grupo_cie10 = st.selectbox(
    "Grupo CIE10",
    [
        'Circulatorio',
        'Congénitas',
        'Digestivo',
        'Embarazo',
        'Endocrinas',
        'Factores de salud',
        'Genitourinario',
        'Infecciosas y parasitarias',
        'Mentales',
        'Musculoesquelético',
        'No clasificado',
        'Perinatales',
        'Piel',
        'Respiratorio',
        'Sentidos (ojo/oído)',
        'Sistema nervioso',
        'Síntomas',
        'Traumatismos',
        'Tumores'
    ]
)

# =========================
# Crear registro
# =========================

nuevo_paciente = {
    
    'edad_anios': edad_anios,

    'ViaIngreso_2': 0,
    'ViaIngreso_3': 0,
    'ViaIngreso_4': 0,

    'CausaExterna_2': 0,
    'CausaExterna_Otros': 0,
    'CausaExterna_5': 0,
    'CausaExterna_7': 0,
    'CausaExterna_8': 0,
    'CausaExterna_10': 0,
    'CausaExterna_11': 0,
    'CausaExterna_13': 0,
    'CausaExterna_14': 0,
    'CausaExterna_15': 0,

    'TipoUsuario_2': 0,
    'TipoUsuario_3': 0,
    'TipoUsuario_4': 0,
    'TipoUsuario_5': 0,
    'TipoUsuario_Otros': 0,

    'Sexo_M': 0,

    'grupo_cie10_Circulatorio': 0,
    'grupo_cie10_Congénitas': 0,
    'grupo_cie10_Digestivo': 0,
    'grupo_cie10_Embarazo': 0,
    'grupo_cie10_Endocrinas': 0,
    'grupo_cie10_Factores de salud': 0,
    'grupo_cie10_Genitourinario': 0,
    'grupo_cie10_Infecciosas y parasitarias': 0,
    'grupo_cie10_Mentales': 0,
    'grupo_cie10_Musculoesquelético': 0,
    'grupo_cie10_No clasificado': 0,
    'grupo_cie10_Perinatales': 0,
    'grupo_cie10_Piel': 0,
    'grupo_cie10_Respiratorio': 0,
    'grupo_cie10_Sentidos (ojo/oído)': 0,
    'grupo_cie10_Sistema nervioso': 0,
    'grupo_cie10_Síntomas': 0,
    'grupo_cie10_Traumatismos': 0,
    'grupo_cie10_Tumores': 0
}

# =========================
# Activar variables
# =========================

if via_ingreso == 2:
    nuevo_paciente['ViaIngreso_2'] = 1
elif via_ingreso == 3:
    nuevo_paciente['ViaIngreso_3'] = 1
elif via_ingreso == 4:
    nuevo_paciente['ViaIngreso_4'] = 1

if causa_externa != '1':
    nuevo_paciente[f'CausaExterna_{causa_externa}'] = 1

if tipo_usuario != '1':
    nuevo_paciente[f'TipoUsuario_{tipo_usuario}'] = 1

if sexo == 'M':
    nuevo_paciente['Sexo_M'] = 1

nuevo_paciente[f'grupo_cie10_{grupo_cie10}'] = 1

# =========================
# Predicción
# =========================

if st.button("Predecir"):

    datos = pd.DataFrame([nuevo_paciente])

    prediccion = modelo.predict(datos)

    st.success(f"Días estimados de hospitalización: {prediccion[0]:.2f}")
