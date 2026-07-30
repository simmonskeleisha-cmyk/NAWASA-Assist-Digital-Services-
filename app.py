import streamlit as st

# ==========================================
# PAGE CONFIGURATION & METADATA
# ==========================================
st.set_page_config(
    page_title="NAWASA | Customer Support & Assistance",
    page_icon="🪖",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ==========================================
# CUSTOM STYLING (CSS)
# Background: #FFFFFF
# Brand Colors: #0678ff, #4a8ae0, #fe8b02
# Primary Font: Halis | Secondary Font: Parlour Pro
# ==========================================
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@300;400;600;700&family=Playfair+Display:ital,wght@0,600;1,400&display=swap');

    /* Global Typography & Background */
    html, body, [class*="css"] {
        font-family: 'Halis', 'Montserrat', sans-serif;
        background-color: #FFFFFF;
        color: #1A202C;
    }

    /* Primary Headings - Sub Font Stylings (Parlour Pro style fallback) */
    h1, h2, h3, .sub-font {
        font-family: 'Parlour Pro', 'Playfair Display', Georgia, serif !important;
        color: #0678ff;
    }

    /* Calm Light Water Background Gradient & Motifs */
    .stApp {
        background: linear-gradient(180deg, #FFFFFF 0%, #F4F9FF 60%, #EBF4FF 100%);
        background-attachment: fixed;
    }

    .water-ripple-header {
        background: linear-gradient(135deg, rgba(6,120,255,0.08) 0%, rgba(74,138,224,0.12) 100%);
        border-bottom: 3px solid #0678ff;
        padding: 2rem 2rem 1.5rem 2rem;
        border-radius: 0 0 20px 20px;
        box-shadow: 0px 4px 15px rgba(6, 120, 255, 0.05);
    }

    /* Blue Construction Helmet Notification Icon (#0678ff) */
    .helmet-badge {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        background-color: rgba(6, 120, 255, 0.12);
        border: 2px solid #0678ff;
        border-radius: 50%;
        width: 44px;
        height: 44px;
        color: #0678ff;
        font-size: 22px;
        margin-right: 12px;
        box-shadow: 0 2px 6px rgba(6, 120, 255, 0.2);
    }

    .notice-banner {
        background-color: #FFF9F2;
        border-left: 4px solid #fe8b02;
        padding: 1rem;
        border-radius: 6px;
        margin-top: 1rem;
        margin-bottom: 1.5rem;
    }

    /* Motto Styling */
    .nawasa-motto {
        font-size: 0.85rem;
        color: #4a8ae0;
        font-style: italic;
        letter-spacing: 0.5px;
        margin-top: 8px;
    }

    /* Values Card Styling */
    .values-card {
        background: #FFFFFF;
        border: 1px solid rgba(74, 138, 224, 0.2);
        border-radius: 12px;
        padding: 1.2rem;
        box-shadow: 0px 2px 8px rgba(0,0,0,0.03);
        margin-top: 0.5rem;
    }
    </style>
""", unsafe_allow_html=True)

# ==========================================
# NAWASA KNOWLEDGE BASE & RESPONSE ENGINE
# ==========================================
CORE_VALUES = (
    "Excellence in operations and service delivery, social responsibility at the community and national levels, "
