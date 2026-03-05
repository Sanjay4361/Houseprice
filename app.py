import streamlit as st

st.title("simple calculator application")

a = st.number_input('Enter the Number')
b = st.number_input('Enter the b values')
st.write("the sum is",a+b)