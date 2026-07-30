import streamlit as st
import re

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
# Colors: #FFFFFF (bg), #0678ff (primary), #4a8ae0 (secondary), #fe8b02 (accent)
# Fonts: Halis (primary), Parlour Pro (sub-font/headings fallback)
# Motifs: Light water waves and ripples
# ==========================================
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@300;400;600;700&family=Playfair+Display:ital,wght@0,600;1,400&display=swap');

    /* Global Typography & Palette */
    html, body, [class*="css"]  {
        font-family: 'Halis', 'Montserrat', sans-serif;
        background-color: #FFFFFF;
        color: #1A202C;
    }

    /* Primary Headings - Sub Font Stylings (Parlour Pro styled aesthetic) */
    h1, h2, h3, .sub-font {
        font-family: 'Parlour Pro', 'Playfair Display', Georgia, serif !important;
        color: #0678ff;
    }

    /* Calm Light Water Background & Wave Motif Styling */
    .stApp {
        background: linear-gradient(180deg, #FFFFFF 0%, #F4F9FF 60%, #EBF4FF 100%);
        background-attachment: fixed;
    }
    
    .water-ripple-header {
        background: linear-gradient(135deg, rgba(6,120,255,0.08) 0%, rgba(74,138,224,0.12) 100%);
        border-bottom: 3px solid #0678ff;
        padding: 2.5rem 2rem 2rem 2rem;
        border-radius: 0 0 20px 20px;
        box-shadow: 0px 4px 15px rgba(6, 120, 255, 0.05);
        position: relative;
    }

    /* Construction Helmet Notification Icon */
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
        margin-bottom: 1.5rem;
    }

    /* Motto Footer Styling */
    .nawasa-motto {
        font-size: 0.85rem;
        color: #4a8ae0;
        font-style: italic;
        letter-spacing: 0.5px;
        margin-top: 5px;
    }

    /* Values Card Styling */
    .values-card {
        background: #FFFFFF;
        border: 1px solid rgba(74, 138, 224, 0.2);
        border-radius: 12px;
        padding: 1.2rem;
        box-shadow: 0px 2px 8px rgba(0,0,0,0.03);
        margin-top: 1rem;
    }

    /* Chat bubble enhancements */
    .stChatMessage {
        border-radius: 12px;
    }
    </style>
""", unsafe_allow_html=True)

# ==========================================
# NAWASA KNOWLEDGE BASE & TONE ENGINE
# ==========================================
CORE_VALUES = (
    "Excellence in operations and service delivery, social responsibility at the community and national levels, "
    "accountability at all levels to all stakeholders, innovation and creativity in operations and service delivery, "
    "outreaching and networking with stakeholders and having a culture of continuous improvement and a healthy working environment."
)
MOTTO = "Committed to meeting customer's needs."

def generate_nawasa_response(user_input: str, lang: str) -> str:
    text = user_input.lower()
    
    # Keyword Detectors across English, Grenadian Dialect, French, and Spanish
    outage_keywords = [
        "outage", "no water", "cut off", "doh have no water", "water gone", "dry tap",
        "pas d'eau", "coupure d'eau", "panne", "sin agua", "corte de agua", "falta de agua"
    ]
    burst_keywords = [
        "burst", "leak", "pipe bust", "pipe leak", "water running", "leaking",
        "fuite", "tuyau cassé", "écoulement", "fuga", "tubería rota", "goteo"
    ]
    bill_keywords = [
        "bill", "payment", "pay", "cost", "how much", "where ah could pay", "check me bill",
        "facture", "payer", "combien", "pagar", "factura", "cuenta", "costo"
    ]
    plan_keywords = [
        "payment plan", "installment", "easy payment", "gimme a plan", "arrangement",
        "plan de paiement", "échéancier", "plan de pago", "cuotas"
    ]
    disconnection_keywords = [
        "disconnection", "disconnect", "reconnection", "reconnect", "turn off", "turn back on",
        "déconnexion", "coupure", "rétablissement", "desconexión", "reconexión", "reconexió"
    ]
    meter_keywords = [
        "meter", "reading", "estimate", "measure", "gauge",
        "compteur", "estimation", "medidor", "lectura", "estimación"
    ]
    contact_hours_keywords = [
        "hours", "opening time", "open", "location", "address", "phone", "contact", "office", "where",
        "horaires", "adresse", "téléphone", "bureau", "horario", "ubicación", "dirección", "teléfono"
    ]

    # Check for relevant topics and format empathic/informative responses
    if any(k in text for k in outage_keywords):
        if lang == "Grenadian Dialect":
            return (
                "We real sorry to hear dat your water supply cut off! 💧 "
                "Outages can happen during scheduled maintenance or emergency pipe repairs. "
                "Please call our Emergency Line at **292** or WhatsApp us at **405-5245 / 459-6064** right away so our team can investigate!"
            )
        elif lang == "French":
            return (
                "Nous sommes sincèrement désolés pour l'interruption de votre service d'eau. 💧 "
                "Pour signaler une coupure, veuillez contacter notre ligne d'urgence au **292** ou par WhatsApp au **405-5245 / 459-6064**."
            )
        elif lang == "Spanish":
            return (
                "Lamentamos profundamente la interrupción en su servicio de agua. 💧 "
                "Para reportar un corte, comuníquese con nuestra línea de emergencia al **292** o por WhatsApp al **405-5245 / 459-6064**."
            )
        else:
            return (
                "We sincerely apologize for any inconvenience caused by the water supply interruption. 💧 "
                "Outages usually occur due to necessary maintenance or emergency system upgrades. "
                "You can report outages directly via our 24/7 Emergency Line at **292**, WhatsApp at **405-5245 / 459-6064**, or email `communications@nawasa.gd`."
            )

    elif any(k in text for k in burst_keywords):
        if lang == "Grenadian Dialect":
            return (
                "Thanks plenty for reporting dat pipe bust! We appreciate your quick eye. 🛠️ "
                "Please send the location or picture to our WhatsApp at **405-5245**, **459-6064**, or **405-9143** so our maintenance team can handle it fast."
            )
        elif lang == "French":
            return (
                "Merci d'avoir signalé cette fuite d'eau. 🛠️ "
                "Veuillez envoyer l'emplacement à notre équipe via WhatsApp au **405-5245** ou par téléphone au **(473) 440-2155**."
            )
        elif lang == "Spanish":
            return (
                "Muchas gracias por reportar esta fuga de agua. 🛠️ "
                "Por favor envíe los detalles de la ubicación a través de WhatsApp al **405-5245** o llame al **(473) 440-2155**."
            )
        else:
            return (
                "Thank you for notifying us about the burst pipe or water leak! 🛠️ "
