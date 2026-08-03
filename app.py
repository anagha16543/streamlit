import streamlit as st
st.title("my first streamlit app")

age=st.number_input("enter ur age")
if st.button("submit"):
  if age>=18:
    st.success("you are eligible to vote")
  else:
    st.write("sorry you are not eligible")
