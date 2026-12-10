import streamlit as st

st.title("Mijn luchtkwaliteit")

temperatuur = 21.4
luchtvochtigheid = 45

st.metric("Temperatuur", f"{temperatuur} °C")
st.metric("Luchtvochtigheid", f"{luchtvochtigheid} %")
