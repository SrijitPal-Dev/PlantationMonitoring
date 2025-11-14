import streamlit as st
from home import show_home
from dashboard import show_dashboard
from about import show_about
from contact import show_contact
from signup import signup_view, login_view

# ---- Custom CSS for sidebar and theme ----
st.markdown("""
<style>
/* ===== GLOBAL RESPONSIVE STYLES ===== */
* {
    box-sizing: border-box;
}

/* Main container responsive padding */
.main .block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    padding-left: 2rem;
    padding-right: 2rem;
    max-width: 1200px;
}

/* Smooth transitions for all interactive elements */
button, input, select, textarea, a {
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

/* ===== SIDEBAR STYLES ===== */
[data-testid="stSidebar"] > div:first-child {
    background: linear-gradient(135deg, #232946 0%, #2b2c45 100%);
    height: 100%;
    padding: 2.2rem 1.6rem 2.2rem 1.6rem;
    box-shadow: 2px 0 20px rgba(60,90,170,0.15);
    display: flex;
    flex-direction: column;
    justify-content: flex-start;
    align-items: stretch;
    backdrop-filter: blur(10px);
}

/* Sidebar logo/title */
.sidebar-logo {
    text-align: left;
    font-size: 1.4rem;
    font-weight: bold;
    color: #f4f4f7;
    letter-spacing: 1px;
    margin-bottom: 2rem;
    padding-bottom: 2rem;
    margin-top: 0;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    animation: fadeInDown 0.6s ease-out;
}

.sidebar-subtitle {
    color: #a6a7b0;
    text-align: center;
    font-size: 1rem;
    margin-bottom: 2.2rem;
}

/* Nav alignment and radio-label clean up */
label[role="radio"] {
    margin-bottom: 0.45rem;
    padding-left: 0.28rem;
    transition: all 0.3s ease;
}

label[role="radio"]:hover {
    transform: translateX(5px);
}

.stRadio > div { 
    gap: .7rem; 
}

section[tabindex="0"] div[data-testid="stRadio"] > label {
    justify-content: flex-start !important;
}

div[data-testid="stSidebarNav"] { 
    margin-bottom: 2rem !important; 
}

.stSidebar .element-container button, .sidebar-nav .nav-btn {
    width: 100%;
    padding: 1rem;
    margin: 1.1rem 0 0.8rem 0;
    font-weight: bold;
    border-radius: 12px;
    color: #f4f4f7;
    background: linear-gradient(90deg,#667eea 0%, #764ba2 100%);
    border: none;
    font-size: 1rem;
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    box-shadow: 0 4px 12px rgba(102,126,234,0.25);
    position: relative;
    overflow: hidden;
}

.stSidebar .element-container button::before, .sidebar-nav .nav-btn::before {
    content: '';
    position: absolute;
    top: 0;
    left: -100%;
    width: 100%;
    height: 100%;
    background: linear-gradient(90deg, transparent, rgba(255,255,255,0.2), transparent);
    transition: left 0.5s;
}

.stSidebar .element-container button:hover::before, .sidebar-nav .nav-btn:hover::before {
    left: 100%;
}

.stSidebar .element-container button:hover, .sidebar-nav .nav-btn:hover {
    background: linear-gradient(90deg,#764ba2 0%,#667eea 100%);
    color: #fff;
    transform: translateY(-2px) scale(1.02);
    box-shadow: 0 8px 20px rgba(102,126,234,0.4);
}

.stSidebar .element-container button:active, .sidebar-nav .nav-btn:active {
    transform: translateY(0) scale(0.98);
}

.sidebar-logout {
    margin-top: 2.7rem;
    background: #232946 !important;
    color: #ff6262 !important;
    border: 2px solid #ff6262 !important;
    font-weight: bold;
    transition: all 0.3s ease;
    box-shadow: 0 2px 8px rgba(255,98,98,0.2);
}

.sidebar-logout:hover {
    background: #ff6262 !important;
    color: #fff !important;
    border-color: #ff8484 !important;
    transform: translateY(-2px);
    box-shadow: 0 6px 16px rgba(255,98,98,0.4);
}

.sidebar-social {
    font-size:1.18rem;
    color:#a6a7b0;
    text-align:center;
    margin-top:2.3rem;
    letter-spacing:0.16em;
}

/* ===== RESPONSIVE BREAKPOINTS ===== */
/* Tablet */
@media (max-width: 950px) {
    [data-testid="stSidebar"] > div:first-child {
        min-width: 148px !important;
        max-width: 196px !important;
        padding: 1rem 0.7rem 1rem 0.8rem !important;
    }
    .sidebar-logo { 
        font-size: 1.08rem; 
        margin-bottom: 1.5rem;
        padding-bottom: 1.5rem;
    }
    .sidebar-subtitle { 
        font-size: .90rem; 
        margin-bottom: 1.5rem;
    }
    .sidebar-social { 
        font-size: 1rem; 
        margin-top: 1.5rem;
    }
    .main .block-container {
        padding-left: 1.5rem;
        padding-right: 1.5rem;
    }
}

/* Mobile */
@media (max-width: 768px) {
    [data-testid="stSidebar"] > div:first-child {
        min-width: 120px !important;
        max-width: 160px !important;
        padding: 0.8rem 0.5rem 0.8rem 0.6rem !important;
    }
    .sidebar-logo { 
        font-size: 0.95rem; 
        margin-bottom: 1rem;
        padding-bottom: 1rem;
    }
    .sidebar-subtitle { 
        font-size: 0.8rem; 
        margin-bottom: 1rem;
    }
    .stSidebar .element-container button, .sidebar-nav .nav-btn {
        padding: 0.75rem;
        font-size: 0.9rem;
        margin: 0.8rem 0 0.6rem 0;
    }
    .main .block-container {
        padding-left: 1rem;
        padding-right: 1rem;
        padding-top: 1.5rem;
    }
}

/* Small Mobile */
@media (max-width: 480px) {
    .main .block-container {
        padding-left: 0.75rem;
        padding-right: 0.75rem;
        padding-top: 1rem;
    }
}

/* ===== ANIMATIONS ===== */
@keyframes fadeInDown {
    from {
        opacity: 0;
        transform: translateY(-20px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@keyframes fadeInUp {
    from {
        opacity: 0;
        transform: translateY(20px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@keyframes slideInLeft {
    from {
        opacity: 0;
        transform: translateX(-30px);
    }
    to {
        opacity: 1;
        transform: translateX(0);
    }
}

@keyframes pulse {
    0%, 100% {
        transform: scale(1);
    }
    50% {
        transform: scale(1.05);
    }
}

/* ===== ENHANCED BUTTON STYLES ===== */
.stButton > button {
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    border-radius: 12px;
    font-weight: 600;
    box-shadow: 0 4px 12px rgba(102,126,234,0.25);
}

.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 20px rgba(102,126,234,0.4);
}

.stButton > button:active {
    transform: translateY(0);
}

/* ===== ENHANCED INPUT STYLES ===== */
.stTextInput > div > div > input,
.stSelectbox > div > div > select,
.stTextArea > div > div > textarea {
    border-radius: 10px;
    border: 1.5px solid rgba(255, 255, 255, 0.1);
    transition: all 0.3s ease;
    background: rgba(255, 255, 255, 0.05);
}

.stTextInput > div > div > input:focus,
.stSelectbox > div > div > select:focus,
.stTextArea > div > div > textarea:focus {
    border-color: #667eea;
    box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.2);
    background: rgba(255, 255, 255, 0.08);
}

/* ===== CARD HOVER EFFECTS ===== */
.card-hover {
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

.card-hover:hover {
    transform: translateY(-5px);
    box-shadow: 0 12px 30px rgba(102, 126, 234, 0.3);
}

/* ===== GLASSMORPHISM EFFECT ===== */
.glass-effect {
    background: rgba(255, 255, 255, 0.05);
    backdrop-filter: blur(10px);
    -webkit-backdrop-filter: blur(10px);
    border: 1px solid rgba(255, 255, 255, 0.1);
}

/* ===== GRADIENT TEXT ===== */
.gradient-text {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}

/* ===== RESPONSIVE COLUMNS ===== */
@media (max-width: 768px) {
    [data-testid="column"] {
        width: 100% !important;
        margin-bottom: 1rem;
    }
}

/* ===== SMOOTH SCROLLING ===== */
html {
    scroll-behavior: smooth;
}

/* ===== ENHANCED IMAGE STYLING ===== */
img {
    border-radius: 12px;
    transition: transform 0.3s ease;
}

img:hover {
    transform: scale(1.02);
}

/* ===== LOADING ANIMATIONS ===== */
@keyframes spin {
    to {
        transform: rotate(360deg);
    }
}

.spinner {
    animation: spin 1s linear infinite;
}
</style>
""", unsafe_allow_html=True)

# --------- SESSION / AUTH MANAGEMENT ----------
if "page" not in st.session_state:
    st.session_state["page"] = "home"
if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False
if "user_data" not in st.session_state:
    st.session_state["user_data"] = None

# --------- ROUTING: Always homepage first ---------
if not st.session_state["logged_in"]:
    if st.session_state["page"] == "home":
        show_home()
    elif st.session_state["page"] == "login":
        login_view()
    elif st.session_state["page"] == "signup":
        signup_view()
    else:
        st.session_state["page"] = "home"
        st.rerun()
else:
    with st.sidebar:
        st.markdown('<div class="sidebar-logo">Plantation Monitoring</div>', unsafe_allow_html=True)
        menu = st.radio(
            "Jump to Page", 
            ["Dashboard", "About Us", "Contact Us"], 
            index=["dashboard", "about", "contact"].index(st.session_state["page"]) 
            if st.session_state["page"] in ["dashboard", "about", "contact"] else 0
        )
        if st.button("Logout", key="sidebar_logout", help="Sign out of your session", use_container_width=True):
            st.session_state["logged_in"] = False
            st.session_state["user_data"] = None
            st.session_state["page"] = "home"
            st.rerun()

    # ---- route to page ----
    if menu == "Dashboard":
        st.session_state["page"] = "dashboard"
    elif menu == "About Us":
        st.session_state["page"] = "about"
    elif menu == "Contact Us":
        st.session_state["page"] = "contact"
    if st.session_state["page"] == "dashboard":
        show_dashboard()
    elif st.session_state["page"] == "about":
        show_about()
    elif st.session_state["page"] == "contact":
        show_contact()
    else:
        show_dashboard()
