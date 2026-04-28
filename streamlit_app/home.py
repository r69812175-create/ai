"""
Home page for Streamlit authentication interface.
"""

import logging

import streamlit as st

from utils.api_client import create_user, login_user, get_api_token

# World-Class Premium CSS
st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;800&display=swap');

        /* Dynamic Animated Background */
        .stApp {
            background: linear-gradient(-45deg, #0f172a, #1e293b, #312e81, #1e1b4b);
            background-size: 400% 400%;
            animation: gradient 15s ease infinite;
            font-family: 'Inter', sans-serif;
            color: #f8fafc;
        }

        @keyframes gradient {
            0% { background-position: 0% 50%; }
            50% { background-position: 100% 50%; }
            100% { background-position: 0% 50%; }
        }
        
        /* Ultra-Premium Glassmorphism Card */
        [data-testid="stForm"] {
            background: rgba(30, 41, 59, 0.4);
            backdrop-filter: blur(20px);
            -webkit-backdrop-filter: blur(20px);
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 32px;
            padding: 3rem;
            box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.5),
                        inset 0 1px 1px rgba(255, 255, 255, 0.1);
            transition: transform 0.3s ease;
        }
        
        [data-testid="stForm"]:hover {
            transform: translateY(-5px);
            border-color: rgba(99, 102, 241, 0.3);
        }
        
        /* Premium Input Styling */
        .stTextInput input {
            background-color: rgba(15, 23, 42, 0.5) !important;
            border: 1px solid rgba(255, 255, 255, 0.1) !important;
            border-radius: 16px !important;
            color: white !important;
            padding: 14px 20px !important;
            font-size: 1rem !important;
            transition: all 0.2s ease !important;
        }
        
        .stTextInput input:focus {
            border-color: #6366f1 !important;
            box-shadow: 0 0 0 4px rgba(99, 102, 241, 0.2) !important;
        }
        
        /* Award-Winning Button */
        .stButton button {
            background: linear-gradient(135deg, #6366f1 0%, #a855f7 100%) !important;
            border: none !important;
            border-radius: 16px !important;
            color: white !important;
            font-weight: 700 !important;
            font-size: 1.1rem !important;
            padding: 1rem 2rem !important;
            text-transform: uppercase;
            letter-spacing: 1px;
            transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275) !important;
            width: 100%;
            margin-top: 1rem !important;
        }
        
        .stButton button:hover {
            transform: scale(1.02) !important;
            box-shadow: 0 20px 25px -5px rgba(99, 102, 241, 0.4) !important;
        }
        
        /* Title Typography */
        h1 {
            font-family: 'Inter', sans-serif;
            font-weight: 800 !important;
            font-size: 3.5rem !important;
            letter-spacing: -2px !important;
            background: linear-gradient(to bottom right, #ffffff 30%, #94a3b8);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            text-align: center;
            margin-bottom: 0.5rem !important;
        }

        .subtitle {
            text-align: center;
            color: #94a3b8;
            font-size: 1.2rem;
            margin-bottom: 3rem;
        }

        /* Radio Buttons */
        .stRadio label {
            color: #94a3b8 !important;
            font-weight: 500 !important;
        }

        /* Hide Streamlit components */
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header {visibility: hidden;}
        
        @media (max-width: 640px) {
            h1 { font-size: 2.5rem !important; }
            [data-testid="stForm"] { padding: 2rem 1.5rem; }
        }
    </style>
""", unsafe_allow_html=True)

st.set_page_config(page_title="Adaptive RAG | World Class AI", page_icon="🌐", layout="centered")

st.markdown("<h1>Adaptive RAG</h1>", unsafe_allow_html=True)
st.markdown("<p class='subtitle'>Next-Generation Agentic Intelligence</p>", unsafe_allow_html=True)

token = ""

# Step 1: Fetch API token only once per session
if "session_id" not in st.session_state:
    token = get_api_token()
    if token:
        st.session_state["session_id"] = token
        st.success("API token initialized.")
    else:
        st.error("Failed to initialize API token.")
        st.stop()

# Step 2: Render login/signup form
with st.form("auth_form"):
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    mode = st.radio("Choose action:", ["Login", "Create Account"])
    submit = st.form_submit_button("Submit")

# Step 3: Handle login/account creation
if submit:
    if not username or not password:
        st.error("Username and password required.")
    else:
        if mode == "Create Account":
            success = create_user(username, password, st.session_state["session_id"])
            if success:
                st.success("User created. Please log in.")
            else:
                st.error("User creation failed.")
        else:
            response = login_user(username, password, st.session_state["session_id"])
            if response and response.get("jwt"):
                st.session_state["jwt_token"] = response["jwt"]
                st.session_state["username"] = username
                st.switch_page("pages/Chat.py")
            else:
                st.error("Login failed. Downstream API error: Received empty JWT token.")

# Debug logs section
with st.expander("📜 Debug Logs"):
    try:
        with open("app.log", "r") as log_file:
            st.text(log_file.read())
    except FileNotFoundError:
        st.warning("Log file not found yet.")
