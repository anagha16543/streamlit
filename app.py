import streamlit as st
st.title("my first streamlit app")

name=st.text_input("enter ur name")
if st.button("submit"):
  st.write(f"Hello,{name}")
