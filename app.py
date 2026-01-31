import streamlit as st
import numpy as np

st.set_page_config(page_title="My First Streamlit App", layout="centered")

st.title("🚀 Simple Streamlit App")
st.write("This is a basic Streamlit application example.")

# User input
number = st.number_input("Enter a number", value=0)

# Button
if st.button("Calculate Square"):
    st.success(f"Square of {number} is {number ** 2}")

# Sidebar
st.sidebar.header("About")
st.sidebar.info("This app is created using Streamlit.")

# Display chart
data = np.random.randn(50)
st.line_chart(data)