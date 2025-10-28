import streamlit as st
from utils.style_loader import load_css
load_css()

def show_contact():
    st.title("📞 Contact Us")
    st.markdown("""
    💌 **Email:** plantationmonitoring@gmail.com  
    🌍 **Address:** Rabindra Bharati Institute, Kolkata  
    """)
