import streamlit as st

def convertir_temperatura(valor, de_unidad, a_unidad):
    """
    Convierte la temperatura entre Celsius, Fahrenheit y Kelvin.
    """
    if de_unidad == a_unidad:
        return valor
    
    # Paso 1: Convertir la unidad de origen a Celsius para estandarizar
    if de_unidad == "Fahrenheit (°F)":
        celsius = (valor - 32) * 5.0 / 9.0
    elif de_unidad == "Kelvin (K)":
        celsius = valor - 273.15
    else: # Ya es Celsius
        celsius = valor
        
    # Paso 2: Convertir de Celsius a la unidad de destino
    if a_unidad == "Fahrenheit (°F)":
        return (celsius * 9.0 / 5.0) + 32
    elif a_unidad == "Kelvin (K)":
        return celsius + 273.15
    else: # Destino es Celsius
        return celsius

# Configuración de la página
st.set_page_config(page_title="Conversor de Temperatura", page_icon="🌡️")

# Título y descripción
st.title("🌡️ Conversor de Temperatura")
st.write("Una aplicación sencilla para convertir grados Celsius, Fahrenheit y Kelvin.")

# Definir las unidades disponibles
unidades = ["Celsius (°C)", "Fahrenheit (°F)", "Kelvin (K)"]

# Crear dos columnas para el diseño de la interfaz
col1, col2 = st.columns(2)

with col1:
    st.subheader("Unidad de origen")
    de_unidad = st.selectbox("Convertir de:", unidades, index=0)
    valor = st.number_input("Introduce la temperatura:", value=0.0, format="%.2f")

with col2:
    st.subheader("Unidad de destino")
    a_unidad = st.selectbox("Convertir a:", unidades, index=1)

# Calcular el resultado automáticamente al cambiar los valores
resultado = convertir_temperatura(valor, de_unidad, a_unidad)

# Mostrar el resultado destacado
st.markdown("---")
st.subheader("Resultado de la conversión:")
st.success(f"**{valor:.2f} {de_unidad}** equivale a **{resultado:.2f} {a_unidad}**")