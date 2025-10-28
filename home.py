import streamlit as st
from utils.style_loader import load_css
load_css()

def show_home():
    st.title("🌱 Plantation Monitoring System")
    st.markdown("""
    Welcome to **Plantation Monitoring System**!  
    Upload drone or aerial images to automatically **segment** and **classify crops** using SAM and ResNet50.
    """)
