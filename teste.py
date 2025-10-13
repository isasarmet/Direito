import streamlit as st

st.title("Meu programa😊")
st.write("Alô, mundo!")

nome = st.text_input("Digite o seu nome:")
humor = st.selectbox("Como você está hoje?", ["Feliz", "Cansado", "Animado", "Triste"])

if nome:
    if humor == "Feliz":
        st.write(f"Que bom, {nome} 😄")
    elif humor == "Cansado":
        st.write(f"Descanse, {nome}. Você merece 😌")
    elif humor == "Animado":
        st.write(f"Uau, {nome}! Que top! 💪")
    else:
        st.write(f"Espero que seu dia melhore, {nome} 💙")
