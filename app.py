import streamlit as st
from home import show_home
from dashboard import show_dashboard
from about import show_about
from contact import show_contact

st.set_page_config(page_title="Plantation Monitoring", layout="centered")

with st.sidebar:
    st.markdown("### Plantation Monitoring")
    st.markdown('<div class="sidebar-divider"></div>', unsafe_allow_html=True)
    page = st.radio("Navigation", ["Home", "Dashboard", "About Us", "Contact"], label_visibility="collapsed")
    st.markdown('<div class="sidebar-divider"></div>', unsafe_allow_html=True)
    st.markdown('<div class="sidebar-footer">© 2025 Plantation Monitoring</div>', unsafe_allow_html=True)

# Handle routing (remove emojis when comparing)
if "Home" in page:
    show_home()
elif "Dashboard" in page:
    show_dashboard()
elif "About" in page:
    show_about()
elif "Contact" in page:
    show_contact()




