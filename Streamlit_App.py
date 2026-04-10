import streamlit as st

st.title("Mi app sencilla en Streamlit")

nombre = st.text_input("Escribe tu nombre:")

if nombre:
    st.write(f"Hola, {nombre} 👋")
else:
    st.write("Escribe tu nombre arriba.")