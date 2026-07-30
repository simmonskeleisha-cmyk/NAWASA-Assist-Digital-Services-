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
    "accountability at all levels to all stakeholders, innovation and creativity in operations and service delivery, "
    "outreaching and networking with stakeholders and having a culture of continuous improvement and a healthy working environment."
)
MOTTO = "Committed to meeting customer's needs."

def generate_nawasa_response(user_input: str, lang: str) -> str:
    text = user_input.lower()

    # Dynamic Multilingual & Dialect Keywords
    outage_kw = ["outage", "no water", "cut off", "doh have no water", "water gone", "dry tap", "pas d'eau", "coupure", "sin agua", "corte"]
    burst_kw = ["burst", "leak", "pipe bust", "pipe leak", "water running", "fuite", "tuyau", "fuga", "tubería"]
    bill_kw = ["bill", "payment", "pay", "cost", "where ah could pay", "check me bill", "facture", "payer", "pagar", "factura"]
    plan_kw = ["payment plan", "installment", "gimme a plan", "arrangement", "plan de paiement", "plan de pago"]
    disconnect_kw = ["disconnection", "disconnect", "reconnection", "reconnect", "déconnexion", "desconexión"]
    meter_kw = ["meter", "reading", "estimate", "measure", "compteur", "medidor", "lectura"]
    contact_kw = ["hours", "open", "opening time", "location", "address", "phone", "contact", "office", "horaires", "bureau", "horario", "ubicación"]

    # --- Match logic with specific tone & language response ---
    if any(k in text for k in outage_kw):
        if lang == "Grenadian Dialect":
            return (
                "We real sorry to hear dat your water supply cut off! 💧 "
                "Outages can happen during scheduled maintenance or emergency pipe repairs. "
                "Please call our Emergency Line at 292 or WhatsApp us at 405-5245 / 459-6064 right away so our team can investigate!"
            )
        elif lang == "French":
            return (
                "Nous sommes sincèrement désolés pour l'interruption de votre service d'eau. 💧 "
                "Pour signaler une coupure, veuillez contacter notre ligne d'urgence au 292 ou par WhatsApp au 405-5245 / 459-6064."
            )
        elif lang == "Spanish":
            return (
                "Lamentamos profundamente la interrupción en su servicio de agua. 💧 "
                "Para reportar un corte, comuníquese con nuestra línea de emergencia al 292 o por WhatsApp al 405-5245 / 459-6064."
            )
        else:
            return (
                "We sincerely apologize for any inconvenience caused by the water supply interruption. 💧 "
                "Outages usually occur due to necessary maintenance or emergency system upgrades. "
                "You can report outages directly via our 24/7 Emergency Line at 292, WhatsApp at 405-5245 / 459-6064, or email communications@nawasa.gd."
            )

    elif any(k in text for k in burst_kw):
        if lang == "Grenadian Dialect":
            return (
                "Thanks plenty for reporting dat pipe bust! We appreciate your quick eye. 🛠️ "
                "Please send the location or picture to our WhatsApp at 405-5245, 459-6064, or 405-9143 so our maintenance team can handle it fast."
            )
        elif lang == "French":
            return (
                "Merci d'avoir signalé cette fuite d'eau. 🛠️ "
                "Veuillez envoyer l'emplacement à notre équipe via WhatsApp au 405-5245 ou par téléphone au (473) 440-2155."
            )
        elif lang == "Spanish":
            return (
                "Muchas gracias por reportar esta fuga de agua. 🛠️ "
                "Por favor envíe los detalles de la ubicación a través de WhatsApp al 405-5245 o llame al (473) 440-2155."
            )
        else:
            return (
                "Thank you for notifying us about the burst pipe or water leak! 🛠️ "
                "Prompt reports help us preserve safe water across Grenada. Please provide the exact location via WhatsApp at 405-5245 / 459-6064 / 405-9143, or call our office at (473) 440-2155."
            )

    elif any(k in text for k in bill_kw):
        return (
            "💳 **NAWASA Bill Payment Options:**\n\n"
            "* **Cash Offices:** Main Office (Carenage), Grenville, and Gouyave.\n"
            "* **Cheque Drop Boxes:** Main Office, Grenville, and Dusty Highway.\n"
            "* **Online Banking:** Scotiabank, Republic Bank, Grenada Co-operative Bank, and CIBC FirstCaribbean.\n"
            "* **Third-Party Payment Outlets:** Western Union, RBTT Bank, and River Sallee Credit Union.\n"
            "* **Bills Due Date:** Bills are payable within 30 days of the bill date."
        )

    elif any(k in text for k in plan_kw):
        return (
            "🤝 **Payment Plans & Assistance:**\n\n"
            "If you are having difficulty paying your balance in full, NAWASA offers an **Easy Payment Plan** installment agreement. "
            "Please visit any NAWASA Cash Office with a valid photo ID and your account number to set up an agreement with a customer service representative."
        )

    elif any(k in text for k in disconnect_kw):
        return (
            "⚠️ **Disconnection Triggers & Reconnection Timelines:**\n\n"
            "* **Disconnection Triggers:** Accounts with an outstanding balance of **$50.00 or more** that are **30 days or more in arrears** are eligible for disconnection.\n"
            "* **Reconnection Process:** Reconnection is authorized only after full settlement of arrears plus the applicable reconnection fee.\n"
            "* **Timeline:** Reconnections are typically processed within **24 to 48 hours** following verified payment clearance."
        )

    elif any(k in text for k in meter_kw):
        return (
            "📊 **Water Meter Reading & Estimates:**\n\n"
            "* NAWASA reads meters monthly to calculate actual consumption.\n"
            "* If meter access is obstructed (e.g., locked gates or overgrown vegetation), an **estimated bill** is generated based on your average usage pattern.\n"
            "* You can submit your current meter reading directly via WhatsApp at **405-5245** or email `communications@nawasa.gd`."
        )

    elif any(k in text for k in contact_kw):
        return (
            "📍 **NAWASA Contact & Office Details:**\n\n"
            "* **Main Office Location:** Carenage, St. George's, Grenada.\n"
            "* **Sub-Offices:** Grenville, Gouyave, Sauteurs, St. David's, Grand Anse, Carriacou & Petit Martinique.\n"
            "* **General Office Hours:** Monday – Friday: 8:00 AM – 4:00 PM.\n"
            "* **Cash Office Hours:** Main Office (7:30 AM – 3:00 PM); Grenville & Gouyave (8:00 AM – 3:00 PM).\n"
            "* **Telephone Lines:** (473) 440-2155 / Emergency Hotline: **292**\n"
            "* **WhatsApp Support:** 405-5245 | 459-6064 | 405-9143"
        )

    else:
        # Out-of-scope redirection
        if lang == "Grenadian Dialect":
            return (
                "Ah real sorry, but ah can only help you with NAWASA water and sewerage services! 🌊 "
                "Please ask me anything about your bill, water outages, burst pipes, payment plans, or office times."
            )
        elif lang == "French":
            return (
                "Je m'excuse, mais je ne peux vous aider que concernant les services d'eau et d'assainissement de NAWASA. 🌊 "
                "N'hésitez pas à poser une question sur vos factures, les fuites, les coupures ou nos horaires d'ouverture."
            )
        elif lang == "Spanish":
            return (
                "Lo siento mucho, pero solo puedo asistirlo con respecto a los servicios de agua y alcantarillado de NAWASA. 🌊 "
                "Por favor pregúnteme sobre facturas, cortes de agua, fugas, planes de pago o nuestros horarios."
            )
        else:
            return (
                "I apologize, but I am specifically configured to assist only with questions related to **NAWASA water and sewerage services** in Grenada. 💧\n\n"
                "Please feel free to ask about bill payments, payment plans, meter readings, reporting burst pipes/outages, or office hours!"
            )


# ==========================================
# HEADER & LANDING PAGE BANNER
# ==========================================
st.markdown(
    """
    <div class="water-ripple-header">
        <div style="display: flex; align-items: center; justify-content: space-between;">
            <div style="display: flex; align-items: center;">
                <div class="helmet-badge" title="NAWASA Field Ops Safety">🪖</div>
                <div>
                    <h1 style="margin: 0; font-size: 2.2rem; font-weight: 700;">NAWASA Customer Support</h1>
                    <p style="margin: 0; color: #4a8ae0; font-weight: 500;">National Water and Sewerage Authority — Grenada</p>
                </div>
            </div>
            <div style="text-align: right;">
                <span style="background-color: #0678ff; color: white; padding: 4px 12px; border-radius: 20px; font-size: 0.8rem; font-weight: 600;">24/7 Virtual Assistant</span>
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

st.write("")

# Motto display
st.markdown(f"<div class='nawasa-motto'>Motto: <em>\"{MOTTO}\"</em></div>", unsafe_allow_html=True)

# Notification banner with Construction Safety Helmet Theme
st.markdown(
    """
    <div class="notice-banner">
        <strong>🪖 Operational Notice:</strong> Urgent water leak or main line break? Call Emergency Line <strong>292</strong> or WhatsApp <strong>(473) 405-5245</strong> for immediate maintenance dispatch.
    </div>
    """,
    unsafe_allow_html=True
)

# ==========================================
# SIDEBAR / CONTROLS & CORE VALUES
# ==========================================
with st.sidebar:
    st.image("https://www.nawasa.gd/templates/nawasa/images/logo.png", use_container_width=True)
    st.title("Settings & Info")

    selected_lang = st.selectbox(
        "🌐 Select Language / Dialect:",
        ["English", "Grenadian Dialect", "French", "Spanish"]
    )

    st.divider()

    st.subheader("Core Values")
    st.markdown(f"<div class='values-card' style='font-size: 0.85rem; line-height: 1.4;'>{CORE_VALUES}</div>", unsafe_allow_html=True)

    st.divider()
    st.markdown("**Quick Emergency Contacts**")
    st.markdown("📞 **General:** (473) 440-2155")
    st.markdown("🚨 **Emergency Hotline:** 292")
    st.markdown("💬 **WhatsApp:** 405-5245 / 459-6064")

# ==========================================
# CHATBOT INTERACTION SECTION
# ==========================================
st.subheader("How can we help you today?")

if "messages" not in st.session_state:
    st.session_state["messages"] = [
        {
            "role": "assistant",
            "content": "Welcome to NAWASA Support! 🌊 How may I assist you with your water services, bill payments, or maintenance today?"
        }
    ]

# Render existing messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# User Chat Input
if user_prompt := st.chat_input("Ask a question (e.g. 'How do I pay my bill?', 'Pipe bust', or 'Pas d'eau')..."):
    st.session_state.messages.append({"role": "user", "content": user_prompt})
    with st.chat_message("user"):
        st.write(user_prompt)

    # Get response and output
    bot_reply = generate_nawasa_response(user_prompt, selected_lang)
    st.session_state.messages.append({"role": "assistant", "content": bot_reply})
    with st.chat_message("assistant"):
        st.write(bot_reply)
