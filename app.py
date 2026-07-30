import streamlit as st
import re

# Set page configuration
st.set_page_config(
    page_title="NAWASA - Customer Assistant",
    page_icon="💧",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Inject Custom CSS for Fonts, Colors, Water Motifs, and Styling
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@300;400;600;700&family=Playfair+Display:ital,wght@0,600;1,400&display=swap');

    /* Theme Palette */
    :root {
        --main-bg: #FFFFFF;
        --primary-blue: #0678ff;
        --secondary-blue: #4a8ae0;
        --accent-orange: #fe8b02;
        --light-water-bg: #f0f7ff;
    }

    /* Base Font Hierarchy */
    html, body, [class*="css"] {
        font-family: 'Halis', 'Montserrat', sans-serif !important;
        background-color: var(--main-bg);
        color: #2c3e50;
    }

    h1, h2, h3, .sub-font {
        font-family: 'Parlour Pro', 'Playfair Display', serif !important;
    }

    /* Soft Water Wave Motif Background Header */
    .header-container {
        background: linear-gradient(135deg, rgba(6, 120, 255, 0.05) 0%, rgba(74, 138, 224, 0.12) 100%);
        padding: 2.5rem 2rem;
        border-radius: 16px;
        border-left: 6px solid var(--primary-blue);
        margin-bottom: 2rem;
        position: relative;
        box-shadow: 0 4px 15px rgba(6, 120, 255, 0.05);
    }

    /* Construction Safety Helmet Notification Icon Element */
    .helmet-badge {
        display: inline-flex;
        align-items: center;
        background-color: #f0f7ff;
        border: 1.5px solid var(--primary-blue);
        color: var(--primary-blue);
        padding: 6px 14px;
        border-radius: 20px;
        font-size: 0.88rem;
        font-weight: 600;
        margin-bottom: 12px;
    }

    .helmet-svg {
        margin-right: 8px;
        fill: var(--primary-blue);
    }

    /* Motto Styling */
    .motto-text {
        font-size: 0.85rem;
        color: #666;
        font-style: italic;
        margin-top: 5px;
    }

    /* Core Values Card */
    .values-card {
        background-color: #ffffff;
        border: 1px solid #e2e8f0;
        border-top: 3px solid var(--secondary-blue);
        border-radius: 10px;
        padding: 1.2rem;
        font-size: 0.88rem;
        line-height: 1.5;
        color: #4a5568;
    }

    /* Accent Badges */
    .accent-tag {
        color: var(--accent-orange);
        font-weight: bold;
    }

    /* Chat Styling */
    .stChatMessage {
        border-radius: 12px;
    }
</style>
""", unsafe_allow_html=True)


# -----------------------------------------------------------------------------
# NAWASA KNOWLEDGE BASE & MULTILINGUAL ENGINE
# -----------------------------------------------------------------------------

def query_nawasa_kb(user_input, language):
    text = user_input.lower()
    
    # Emergency / Burst Pipes / Leaks
    if any(k in text for k in ["leak", "burst", "pipe", "outage", "no water", "emergency", "doh have no water", "fuite", "coupure", "fuga", "corte"]):
        if language == "Grenadian Dialect":
            return (
                "<strong>Real sorry to hear dat you experience water issues!</strong><br><br>"
                "If a pipe bust or water gone in ah area, you could reach NAWASA emergency hotline quick quick at <strong>292</strong>.<br>"
                "You can also WhatsApp dem at <strong>405-5245</strong>, <strong>459-6064</strong>, or <strong>405-9143</strong>.<br>"
                "Provide de location details so team can get it fix."
            )
        elif language == "French":
            return (
                "<strong>Nous sommes désolés pour ce désagrément avec le service d'eau.</strong><br><br>"
                "Pour signaler une fuite d'eau, une rupture de canalisation ou une coupure, veuillez contacter la ligne d'urgence au <strong>292</strong>.<br>"
                "WhatsApp: <strong>405-5245</strong> / <strong>459-6064</strong> / <strong>405-9143</strong>.<br>"
                "E-mail: <em>communications@nawasa.gd</em>."
            )
        elif language == "Spanish":
            return (
                "<strong>Lamentamos sinceramente los inconvenientes con su servicio de agua.</strong><br><br>"
                "Para reportar una fuga, tubería rota o interrupción del servicio, comuníquese a la línea de emergencia al <strong>292</strong>.<br>"
                "WhatsApp: <strong>405-5245</strong> / <strong>459-6064</strong> / <strong>405-9143</strong>.<br>"
                "Correo: <em>communications@nawasa.gd</em>."
            )
        else: # English
            return (
                "<strong>We apologize for the inconvenience caused by any disruption in your service.</strong><br><br>"
                "To report a burst pipe, water outage, or leak emergency, please call NAWASA's 24/7 Emergency Line at <strong>292</strong>.<br>"
                "You may also contact via WhatsApp at <strong>405-5245</strong>, <strong>459-6064</strong>, or <strong>405-9143</strong>, "
                "or email <em>communications@nawasa.gd</em>."
            )

    # Bill Payments & Locations
    elif any(k in text for k in ["pay", "bill", "where ah could pay", "facture", "pagar", "bank", "online"]):
        if language == "Grenadian Dialect":
            return (
                "You can pay NAWASA bill online through <strong>Grenada Co-operative Bank, Republic Bank, or CIBC FirstCaribbean</strong>.<br>"
                "Cash payments can be made at NAWASA Cash Offices (Carenage St. George's, Grenville, Carriacou) or SurePay & Bill Express outlets."
            )
        elif language == "French":
            return (
                "Vous pouvez payer votre facture NAWASA en ligne via Grenada Co-operative Bank, Republic Bank ou CIBC FirstCaribbean.<br>"
                "Paiements en espèces acceptés aux guichets NAWASA (Carenage, Grenville, Carriacou) et dans les centres SurePay/Bill Express."
            )
        elif language == "Spanish":
            return (
                "Puede pagar su factura en línea a través de Grenada Co-operative Bank, Republic Bank o CIBC FirstCaribbean.<br>"
                "Pagos en efectivo disponibles en las oficinas de NAWASA (Carenage, Grenville, Carriacou) y puntos SurePay/Bill Express."
            )
        else:
            return (
                "NAWASA bill payments can be completed through several convenient channels:<br>"
                "• <strong>Online Banking:</strong> Grenada Co-operative Bank, Republic Bank, CIBC FirstCaribbean.<br>"
                "• <strong>In Person:</strong> NAWASA Cash Offices (Carenage St. George's, Grenville, Carriacou).<br>"
                "• <strong>Third-Party Centers:</strong> SurePay, Bill Express, and Cheque Drop Boxes."
            )

    # Payment Plans & Disconnections
    elif any(k in text for k in ["plan", "disconnect", "reconnect", "cutoff", "arrears", "gimme a plan", "coupure", "corte"]):
        if language == "Grenadian Dialect":
            return (
                "If arrears pass <strong>$50.00 EC</strong> or bill past 30 days, disconnection can trigger.<br>"
                "If you having hard time to pay full amount, NAWASA offers <strong>Easy Payment Plans</strong>.<br>"
                "Once disconnected, full balance + reconnection fee must be cleared, and service back on within 48 hours."
            )
        elif language == "French":
            return (
                "Le service peut être interrompu si le solde impayé dépasse <strong>50,00 $ EC</strong> après 30 jours.<br>"
                "Un plan de paiement échelonné (Easy Payment Plan) est disponible.<br>"
                "Après règlement, la rétablissement s'effectue dans un délai de 48 heures."
            )
        elif language == "Spanish":
            return (
                "El corte de servicio se aplica si los atrasos superan los <strong>$50.00 EC</strong> tras 30 días.<br>"
                "Ofrecemos Planes de Pago Fáciles previa evaluación.<br>"
                "Una vez saldada la deuda y la tarifa, la reconexión se realiza dentro de las 48 horas."
            )
        else:
            return (
                "• <strong>Disconnection Triggers:</strong> Outstanding balances exceeding $50.00 EC past the 30-day payment term.<br>"
                "• <strong>Payment Plans:</strong> NAWASA offers an <em>Easy Payment Plan</em> arrangement for customers needing structured options.<br>"
                "• <strong>Reconnection Timeline:</strong> Upon settling full arrears and reconnection fees, restoration is completed within 24 to 48 hours."
            )

    # Metering & Estimates
    elif any(k in text for k in ["meter", "estimate", "measure", "read"]):
        return (
            "<strong>Water Metering & Bill Estimates:</strong><br>"
            "Meters are read monthly by NAWASA field officers. If a meter is inaccessible, an estimated bill based on your historical average consumption is generated.<br>"
            "You can submit your own meter reading directly to customer care if required."
        )

    # Office Opening Hours & Contact Info
    elif any(k in text for k in ["hours", "open", "location", "contact", "address", "phone", "horaires", "horario"]):
        return (
            "<strong>NAWASA Contact & Hours:</strong><br>"
            "• <strong>Headquarters:</strong> The Carenage, St. George's, Grenada.<br>"
            "• <strong>Opening Hours:</strong> Monday – Friday, 8:00 AM – 4:00 PM.<br>"
            "• <strong>General Phone:</strong> (473) 440-2155 / 2731<br>"
            "• <strong>Emergency Line:</strong> 292<br>"
            "• <strong>Email:</strong> nawasa@nawasa.gd / communications@nawasa.gd"
        )

    # Fallback
    else:
        if language == "Grenadian Dialect":
            return "Ah hear you. Please specify if you asking about bills, burst pipes, payment plans, water meters, or opening hours so ah could assist you properly."
        elif language == "French":
            return "Merci de préciser votre demande concernant nos services, factures, fuites ou horaires d'ouverture."
        elif language == "Spanish":
            return "Por favor especifique su consulta sobre servicios, facturas, fugas u horarios de atención."
        else:
            return "Thank you for reaching out. Please select from or ask about bill payments, reporting leaks, payment plans, metering, or office hours for detailed support."


# -----------------------------------------------------------------------------
# UI LAYOUT
# -----------------------------------------------------------------------------

# Sidebar Controls & Language Selector
with st.sidebar:
    st.image("https://www.nawasa.gd/templates/nawasa/images/logo.png", use_container_width=True)
    st.markdown("### Preferences & Language")
    language = st.selectbox(
        "Select Language / Dialect",
        ["English", "Grenadian Dialect", "French", "Spanish"]
    )
    
    st.markdown("---")
    st.markdown("#### Core Values")
    st.markdown(
        "<div class='values-card'>"
        "• Excellence in operations & service delivery<br>"
        "• Social responsibility at community & national levels<br>"
        "• Accountability at all levels to all stakeholders<br>"
        "• Innovation and creativity in operations<br>"
        "• Continuous improvement & healthy working environment"
        "</div>",
        unsafe_allow_html=True
    )

# Header Section
st.markdown(f"""
<div class="header-container">
    <div class="helmet-badge">
        <svg class="helmet-svg" width="18" height="18" viewBox="0 0 24 24">
            <path d="M12 2C7.03 2 3 6.03 3 11v3h18v-3c0-4.97-4.03-9-9-9zm-8 14h16v2H4v-2z"/>
        </svg>
        Field Ops Status: Active Maintenance Scheduled
    </div>
    <h1 style="color: #0678ff; margin:0; font-size: 2.2rem;">NAWASA Customer Digital Assistant</h1>
    <p style="margin-top: 5px; color: #4a8ae0; font-weight: 500;">Safe, reliable water service delivery across Grenada, Carriacou & Petite Martinique.</p>
    <p class="motto-text">"Committed to meeting customer's needs."</p>
</div>
""", unsafe_allow_html=True)

# Quick Assistance Buttons
st.markdown("##### Quick Inquiries")
col1, col2, col3, col4 = st.columns(4)

prompt_input = None
if col1.button("🚨 Report Burst Pipe"):
    prompt_input = "How do I report a burst pipe or emergency?"
if col2.button("💳 Pay Water Bill"):
    prompt_input = "Where and how can I pay my bill?"
if col3.button("📋 Payment Plans"):
    prompt_input = "What are the disconnection triggers and payment plans?"
if col4.button("🕒 Office Hours"):
    prompt_input = "What are the office opening times and contact info?"

# Chat History Session State Initialization
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Welcome to NAWASA Customer Assistance. How may we serve you today?"}
    ]

# Display Existing Chat
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"], unsafe_allow_html=True)

# Handle Input (Chat Box or Quick Action Buttons)
chat_user_input = st.chat_input("Type your question here...")
active_input = chat_user_input if chat_user_input else prompt_input

if active_input:
    # Append User Message
    st.session_state.messages.append({"role": "user", "content": active_input})
    with st.chat_message("user"):
        st.markdown(active_input)

    # Process Response
    bot_response = query_nawasa_kb(active_input, language)
    st.session_state.messages.append({"role": "assistant", "content": bot_response})
    
    with st.chat_message("assistant"):
        st.markdown(bot_response, unsafe_allow_html=True)
