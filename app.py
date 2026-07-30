import streamlit as st
import re

# ==========================================
# 1. STREAMLIT PAGE CONFIGURATION
# ==========================================
st.set_page_config(
    page_title="NAWASA Customer Care & Virtual Assistant",
    page_icon="💧",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# 2. CUSTOM CSS & WATER MOTIFS (DESIGN SYSTEM)
# ==========================================
custom_css = """
<style>
    @import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@300;400;600;700&family=Playfair+Display:wght@600;700&display=swap');

    :root {
        --bg-white: #FFFFFF;
        --blue-primary: #0678ff;
        --blue-soft: #4a8ae0;
        --orange-accent: #fe8b02;
        --font-main: 'Halis', 'Montserrat', sans-serif;
        --font-sub: 'Parlour Pro', 'Playfair Display', serif;
    }

    .stApp {
        background-color: var(--bg-white);
        background-image: 
            radial-gradient(circle at 10% 20%, rgba(6, 120, 255, 0.03) 0%, transparent 20%),
            radial-gradient(circle at 90% 80%, rgba(74, 138, 224, 0.04) 0%, transparent 25%),
            radial-gradient(circle at 50% 50%, rgba(6, 120, 255, 0.02) 0%, transparent 50%);
        font-family: var(--font-main);
        color: #2c3e50;
    }

    h1, h2, h3 {
        font-family: var(--font-sub) !important;
        color: var(--blue-primary) !important;
    }

    .hero-card {
        background: linear-gradient(135deg, #ffffff 0%, #f0f7ff 100%);
        border-left: 6px solid var(--blue-primary);
        box-shadow: 0 4px 15px rgba(6, 120, 255, 0.08);
        padding: 24px;
        border-radius: 12px;
        margin-bottom: 25px;
    }

    .motto-text {
        font-size: 0.82rem;
        font-style: italic;
        color: #666;
        margin-top: 4px;
    }

    .helmet-badge {
        display: inline-flex;
        align-items: center;
        background-color: rgba(6, 120, 255, 0.1);
        color: var(--blue-primary);
        padding: 6px 14px;
        border-radius: 20px;
        font-weight: 600;
        font-size: 0.88rem;
        border: 1px solid rgba(6, 120, 255, 0.2);
    }

    .core-values-box {
        background-color: #fafbfc;
        border: 1px solid #e1e8ed;
        border-radius: 10px;
        padding: 18px;
        margin-top: 15px;
        font-size: 0.88rem;
        color: #4a5568;
        line-height: 1.5;
    }

    .core-values-title {
        font-family: var(--font-main);
        font-weight: 700;
        color: var(--blue-soft);
        text-transform: uppercase;
        font-size: 0.8rem;
        letter-spacing: 1px;
        margin-bottom: 6px;
    }

    .stChatMessage {
        border-radius: 12px !important;
        padding: 12px 18px !important;
        margin-bottom: 10px !important;
    }
    
    .stButton>button {
        border-radius: 20px;
        border: 1px solid var(--blue-soft);
        color: var(--blue-primary);
        background-color: #ffffff;
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        background-color: var(--blue-primary);
        color: #ffffff;
        border-color: var(--blue-primary);
    }
</style>
"""
st.markdown(custom_css, unsafe_allow_html=True)

# ==========================================
# 3. HELMET
