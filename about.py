import streamlit as st
from utils.style_loader import load_css
load_css()

def show_about():
    st.title("ℹ️ About Us")
    st.markdown("""
    This system leverages **Meta's SAM** for segmentation and **ResNet50** for crop classification.  
    Developed for efficient monitoring of agricultural plantations.
    """)
