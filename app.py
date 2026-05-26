import streamlit as st

st.title("AI Travel Planner")

name = st.text_input("Enter destination")

if st.button("Generate Plan"):
    st.write(f"Your AI trip plan for {name} is ready!")