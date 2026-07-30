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
    /* Import Web Fallback Fonts matching Halis & Parlour Pro */
    @import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@300;400;600;700&family=Playfair+Display:wght@600;700&display=swap');

    /* Color Variables: White, #0678ff, #4a8ae0, #fe8b02 */
    :root {
        --bg-white: #FFFFFF;
        --blue-primary: #0678ff;
        --blue-soft: #4a8ae0;
        --orange-accent: #fe8b02;
        --font-main: 'Halis', 'Montserrat', sans-serif;
        --font-sub: 'Parlour Pro', 'Playfair Display', serif;
    }

    /* Main Page Background with Soft Water Ripple Motifs */
    .stApp {
        background-color: var(--bg-white);
        background-image: 
            radial-gradient(circle at 10% 20%, rgba(6, 120, 255, 0.03) 0%, transparent 20%),
            radial-gradient(circle at 90% 80%, rgba(74, 138, 224, 0.04) 0%, transparent 25%),
            radial-gradient(circle at 50% 50%, rgba(6, 120, 255, 0.02) 0%, transparent 50%);
        font-family: var(--font-main);
        color: #2c3e50;
    }

    /* Custom Header Styles */
    h1, h2, h3 {
        font-family: var(--font-sub) !important;
        color: var(--blue-primary) !important;
    }

    /* Hero Banner Card */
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

    /* Notification Safety Helmet Badge */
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

    /* Core Values Container */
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

    /* Chat UI Enhancement */
    .stChatMessage {
        border-radius: 12px !important;
        padding: 12px 18px !important;
        margin-bottom: 10px !important;
    }
    
    /* Quick Action Pills */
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
# 3. HELMET NOTIFICATION SVG ICON
# ==========================================
HELMET_SVG = """
<svg width="22" height="22" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg" style="vertical-align: middle; margin-right: 8px;">
    <path d="M12 2C7.03 2 3 6.03 3 11V15H21V11C21 6.03 16.97 2 12 2Z" fill="#0678ff"/>
    <path d="M2 16H22V18H2V16Z" fill="#0678ff"/>
    <path d="M11 5H13V11H11V5Z" fill="#FFFFFF"/>
</svg>
"""

# ==========================================
# 4. KNOWLEDGE BASE & MULTILINGUAL ENGINE
# ==========================================
# Core NAWASA Knowledge Base sourced from official records
KNOWLEDGE_BASE = {
    "office_hours_contacts": {
        "en": (
            "📌 **NAWASA Office Hours & Locations:**\n\n"
            "• **Main Office (The Carenage, St. George's):** Cash Office open 7:30 AM – 3:00 PM (Mon–Fri). General Office 8:00 AM – 4:00 PM.\n"
            "• **Sub-Offices (Grenville & Gouyave):** Cash Office open 8:00 AM – 3:00 PM.\n\n"
            "📞 **Contact Information:**\n"
            "• **General Line:** (473) 440-2155\n"
            "• **Emergency / Leak Reporting Line:** 292\n"
            "• **WhatsApp Support:** 405-5245 / 459-6064 / 405-9143\n"
            "• **Email:** communications@nawasa.gd | nawasa@nawasa.gd"
        ),
        "gd": (
            "📌 **NAWASA Office Hours & Contacts:**\n\n"
            "• **Main Office down Carenage, St. George's:** Cash office open from 7:30 AM to 3:00 PM (Mon–Fri).\n"
            "• **Grenville & Gouyave Sub-Offices:** Open 8:00 AM to 3:00 PM.\n\n"
            "📞 **How to reach us:**\n"
            "• **Call Office:** (473) 440-2155\n"
            "• **Emergency line:** 292\n"
            "• **WhatsApp us:** 405-5245 / 459-6064 / 405-9143"
        ),
        "es": (
            "📌 **Horarios de Oficina y Contacto de NAWASA:**\n\n"
            "• **Oficina Principal (The Carenage, St. George's):** Caja abierta de 7:30 AM a 3:00 PM (Lunes a Viernes).\n"
            "• **Suboficinas (Grenville y Gouyave):** Caja abierta de 8:00 AM a 3:00 PM.\n\n"
            "📞 **Información de Contacto:**\n"
            "• **Línea General:** (473) 440-2155 | **Emergencias:** 292\n"
            "• **WhatsApp:** 405-5245 / 459-6064 / 405-9143"
        ),
        "fr": (
            "📌 **Horaires de Bureau et Contacts de NAWASA :**\n\n"
            "• **Bureau Principal (The Carenage, St. George's) :** Caisse ouverte de 7h30 à 15h00 (Lundi au Vendredi).\n"
            "• **Bureaux Secondaires (Grenville et Gouyave) :** Caisse ouverte de 8h00 à 15h00.\n\n"
            "📞 **Nous Contactez :**\n"
            "• **Téléphone Général :** (473) 440-2155 | **Urgences :** 292\n"
            "• **WhatsApp :** 405-5245 / 459-6064 / 405-9143"
        )
    },
    "bill_payments": {
        "en": (
            "💳 **Bill Payment Options:**\n\n"
            "• **Cash Offices:** Main Office (Carenage), Grenville Sub-Office, Gouyave Sub-Office.\n"
            "• **Cheque Drop Boxes:** Located at Carenage Main Office, Grenville, and Dusty Highway.\n"
            "• **Online Banking:** Scotiabank, Republic Bank Grenada, Grenada Co-operative Bank, and CIBC FirstCaribbean.\n"
            "• **Authorized Payment Centers:** Western Union (Bill Express), RBTT Bank, and River Sallee Credit Union."
        ),
        "gd": (
            "💳 **Where & How You Can Pay Your Bill:**\n\n"
            "• **Pay Cash at Offices:** Main Office on Carenage, Grenville sub-office, or Gouyave.\n"
            "• **Drop Cheque in Box:** Carenage Main Office, Grenville, or Dusty Highway.\n"
            "• **Online Bank Transfer:** Scotia, Republic Bank, Grenada Co-op Bank, or CIBC FirstCaribbean.\n"
            "• **Other Outlets:** Western Union (Bill Express), RBTT, or River Sallee Credit Union."
        ),
        "es": (
            "💳 **Opciones de Pago de Facturas:**\n\n"
            "• **Cajas de Pago:** Oficina Principal (Carenage), Grenville, y Gouyave.\n"
            "• **Buzones de Cheques:** Oficina Principal Carenage, Grenville y Dusty Highway.\n"
            "• **Banca en Línea:** Scotiabank, Republic Bank, Grenada Co-operative Bank y CIBC FirstCaribbean.\n"
            "• **Centros Autorizados:** Western Union (Bill Express), RBTT Bank y River Sallee Credit Union."
        ),
        "fr": (
            "💳 **Options de Paiement des Factures :**\n\n"
            "• **Caisses de Paiement :** Bureau Principal (Carenage), Grenville et Gouyave.\n"
            "• **Boîtes à Chèques :** Bureau Principal Carenage, Grenville et Dusty Highway.\n"
            "• **Banque en Ligne :** Scotiabank, Republic Bank, Grenada Co-operative Bank, et CIBC FirstCaribbean.\n"
            "• **Centres Agréés :** Western Union (Bill Express), RBTT Bank et River Sallee Credit Union."
        )
    },
    "disconnection_reconnection_plans": {
        "en": (
            "⚠️ **Disconnection, Reconnection & Payment Plans:**\n\n"
            "• **Disconnection Triggers:** Bills are due within 30 days of the bill date. Services become eligible for disconnection if an account has a balance of $50.00 or more that is 30+ days in arrears.\n"
            "• **Reconnection Timelines:** Reconnection requires paying full arrears plus the reconnection fee. Services are typically restored within 24 to 48 hours after payment clearance.\n"
            "• **Easy Payment Plan:** If you are facing financial difficulties or disconnection, you can set up an Easy Payment Agreement with NAWASA to settle arrears in flexible monthly installments."
        ),
        "gd": (
            "⚠️ **Disconnection, Reconnection & Easy Payment Plans:**\n\n"
            "• **When Disconnection Happen:** Water bill due 30 days from bill date. If you owe $50.00 or more that over 30 days late, service can cut.\n"
            "• **To Get Reconnected:** You gotta pay off all arrears plus the reconnection fee. Reconnection usually takes up to 48 hours after payment.\n"
            "• **Payment Plan:** If things tight, you can request an 'Easy Payment Plan' agreement at the office to pay down the arrears bit by bit."
        ),
        "es": (
            "⚠️ **Desconexión, Reconexión y Planes de Pago:**\n\n"
            "• **Criterios de Desconexión:** Las facturas vencen a los 30 días. La cuenta es elegible para corte si presenta un saldo adeudado de $50.00 o más con más de 30 días de mora.\n"
            "• **Tiempos de Reconexión:** Se requiere el pago total de la deuda más la tarifa de reconexión. El servicio se restablece en un plazo de 24 a 48 horas.\n"
            "• **Plan de Pago Fácil:** Si tiene dificultades, puede solicitar un acuerdo de Plan de Pago Fácil para liquidar sus saldos pendientes en cuotas."
        ),
        "fr": (
            "⚠️ **Coupure, Rétablissement et Échéanciers :**\n\n"
            "• **Motifs de Coupure :** Les factures sont dues sous 30 jours. Le service est passible de coupure pour tout solde de 50,00 $ ou plus en retard de 30 jours au moins.\n"
            "• **Délais de Rétablissement :** Le rétablissement nécessite le paiement intégral du retard et des frais. La remise en service se fait sous 24 à 48 heures.\n"
            "• **Plan de Paiement Facile :** En cas de difficultés financières, un accord de 'Plan de Paiement Facile' peut être signé pour payer en versements échelonnés."
        )
    },
    "leaks_outages": {
        "en": (
            "🙏 **Empathic Service Response — Reporting Water Leaks & Outages:**\n\n"
            "We sincerely apologize for any inconvenience caused by unexpected water outages or burst pipes. Our technical teams work around the clock to address infrastructure issues.\n\n"
            "🚨 **How to Report Immediately:**\n"
            "• **Emergency Line:** Call **292** or **(473) 440-2155**\n"
            "• **WhatsApp Leak Reporting:** **405-5245**, **459-6064**, or **405-9143**\n"
            "• Please provide your precise location, street name, and landmark to schedule dispatch."
        ),
        "gd": (
            "🙏 **We Sorry About The Water Disturbance / Burst Pipe:**\n\n"
            "We real sorry for any pressure or trouble this outage or pipe bust causing you. Our maintenance crew working hard to get things fix up as fast as possible.\n\n"
            "🚨 **Report It Right Now:**\n"
            "• **Emergency Line:** Call **292** or **(473) 440-2155**\n"
            "• **WhatsApp Leak Hotline:** **405-5245** / **459-6064** / **405-9143**\n"
            "• Tell us your exact spot, street, and landmark so the team can head out."
        ),
        "es": (
            "🙏 **Respuesta de Servicio — Fugas y Cortés de Agua:**\n\n"
            "Le pedimos disculpas sinceras por los inconvenientes causados por fugas o interrupciones en el servicio. Nuestro equipo técnico trabaja para solucionarlo con rapidez.\n\n"
            "🚨 **Cómo Reportar de Inmediato:**\n"
            "• **Línea de Emergencia:** Llame al **292** o al **(473) 440-2155**\n"
            "• **WhatsApp para Fugas:** **405-5245**, **459-6064**, o **405-9143**\n"
            "• Por favor proporcione su ubicación exacta y puntos de referencia."
        ),
        "fr": (
            "🙏 **Assistance en Cas de Fuite ou Coupure d'Eau :**\n\n"
            "Nous vous présentons nos plus sincères excuses pour les désagréments causés par les coupures d'eau ou tuyaux cassés. Nos équipes d'intervention sont mobilisées.\n\n"
            "🚨 **Signaler Immédiatement :**\n"
            "• **Ligne d'Urgence :** Appelez le **292** ou le **(473) 440-2155**\n"
            "• **Signaler par WhatsApp :** **405-5245**, **459-6064**, ou **405-9143**\n"
            "• Indiquez votre adresse exacte et un point de repère pour l'intervention."
        )
    },
    "meter_estimates": {
        "en": (
            "📊 **Water Meter Measuring & Bill Estimates:**\n\n"
            "• **Meter Reading:** NAWASA reads meters monthly in imperial gallons. To track consumption, read the numbers from left to right on your meter dial.\n"
            "• **Bill Estimates:** If a meter reader cannot access your meter (e.g., locked gate, guard dog), an estimated bill is generated based on your past 3-month average consumption. Adjustment is made on the next physical reading."
        ),
        "gd": (
            "📊 **Water Meter Reading & Bill Estimates:**\n\n"
            "• **How Meter Read:** NAWASA read your meter every month in gallons. Read the black digits from left to right to track your use.\n"
            "• **Estimated Bill:** If meter reader can't reach your meter (like gate lock or dog in yard), NAWASA make an estimate using your average past bills. It does balance back on the next proper read."
        ),
        "es": (
            "📊 **Medición de Contadores y Estimación de Facturas:**\n\n"
            "• **Lectura del Contador:** NAWASA realiza lecturas mensuales en galones imperiales.\n"
            "• **Factura Estimada:** Si la lectura física no es posible (ej. portón cerrado), se emite una estimación basada en el promedio de consumo de los últimos 3 meses."
        ),
        "fr": (
            "📊 **Relevé de Compteur et Factures Estimées :**\n\n"
            "• **Relevé du Compteur :** Effectué mensuellement en gallons impériaux.\n"
            "• **Facture Estimée :** Générée si le compteur est inaccessible (ex. portail fermé), basée sur la moyenne des 3 derniers mois."
        )
    }
}

# ==========================================
# 5. INTENT & LANGUAGE DETECTION ENGINE
# ==========================================
def get_bot_response(user_text, selected_lang):
    text_lower = user_text.lower()
    
    # Keyword detection for intent
    is_leak_outage = any(kw in text_lower for kw in [
        "leak", "burst", "pipe", "outage", "no water", "cut off", "flooding", "emergency",
        "doh have no water", "pipe bust", "water gone", "fuite", "coupure", "fuga", "corte"
    ])
    
    is_disconnection_plan = any(kw in text_lower for kw in [
        "disconnect", "reconnect", "plan", "easy payment", "owe", "arrears", "terms",
        "gimme a plan", "disconnexion", "reconexion", "corte"
    ])
    
    is_payment = any(kw in text_lower for kw in [
        "pay", "payment", "bill", "cash", "bank", "online", "where ah could pay", "facture", "pagar"
    ])
    
    is_meter = any(kw in text_lower for kw in [
        "meter", "measure", "estimate", "reading", "gallons", "check me bill", "medidor", "compteur"
    ])
    
    is_contact = any(kw in text_lower for kw in [
        "office", "hours", "open", "time", "location", "address", "phone", "contact", "whatsapp",
        "horaires", "horario", "donde"
    ])

    # Mapping intent to KB key
    if is_leak_outage:
        key = "leaks_outages"
    elif is_disconnection_plan:
        key = "disconnection_reconnection_plans"
    elif is_payment:
        key = "bill_payments"
    elif is_meter:
        key = "meter_estimates"
    elif is_contact:
        key = "office_hours_contacts"
    else:
        # Generic helpful default response based on language selection
        defaults = {
            "en": "I can assist you with NAWASA services including bill payments, payment plans, reporting leaks or water outages, meter readings, estimated bills, and office locations/hours. How may I help you today?",
            "gd": "Ah ready to help you with any NAWASA queries — bill payments, payment plans, reporting pipe busts or outages, meter readings, or office hours. What you'd like to check today?",
            "es": "Puedo ayudarle con servicios de NAWASA como pago de facturas, planes de pago, reporte de fugas o cortes de agua, lectura de medidores y horarios de atención. ¿En qué le puedo colaborar hoy?",
            "fr": "Je peux vous aider avec les services de NAWASA : paiement de factures, échéanciers, signalement de fuites ou coupures d'eau, et horaires de bureau. Comment puis-je vous aider aujourd'hui ?"
        }
        return defaults.get(selected_lang, defaults["en"])

    return KNOWLEDGE_BASE[key].get(selected_lang, KNOWLEDGE_BASE[key]["en"])


# ==========================================
# 6. APP UI & SIDEBAR NAVIGATION
# ==========================================

# Sidebar Settings
with st.sidebar:
    st.image("https://www.nawasa.gd/templates/nawasa/images/logo.png", use_column_width=True, error_bad_large_file=False)
    st.markdown("### 🌐 Language / Idioma / Langue")
    
    lang_choice = st.selectbox(
        "Choose Preferred Language:",
        options=["English", "Grenadian Dialect (Creole)", "Español (Spanish)", "Français (French)"]
    )
    
    lang_code_map = {
        "English": "en",
        "Grenadian Dialect (Creole)": "gd",
        "Español (Spanish)": "es",
        "Français (French)": "fr"
    }
    current_lang = lang_code_map[lang_choice]

    st.markdown("---")
    
    # Status Helmet Badge Notification
    st.markdown(
        f"""
        <div style="background-color: #f0f7ff; padding: 12px; border-radius: 8px; border: 1px solid #cce3ff;">
            {HELMET_SVG} <strong style="color: #0678ff;">Maintenance Status</strong>
            <p style="font-size: 0.8rem; margin-top: 6px; color: #4a5568;">
                Technicians active on network repairs. Emergency response team on standby (Line 292).
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )
    
    st.markdown("---")
    st.markdown("#### 💬 Quick Question Shortcuts")
    
    quick_queries = {
        "en": ["Where can I pay my bill?", "How to report a burst pipe?", "Disconnection rules & plans", "Office opening hours"],
        "gd": ["Where ah could pay me bill?", "Me pipe bust, who to call?", "Disconnection & payment plan", "Office opening times"],
        "es": ["¿Dónde puedo pagar mi factura?", "Reportar una fuga de agua", "Reglas de corte y reconexión", "Horarios de oficina"],
        "fr": ["Où puis-je payer ma facture ?", "Signaler une fuite d'eau", "Règles de coupure et paiement", "Horaires d'ouverture"]
    }

# ==========================================
# 7. MAIN LANDING PAGE HERO SECTION
# ==========================================

# Hero Banner
st.markdown(
    f"""
    <div class="hero-card">
        <div style="display: flex; justify-content: space-between; align-items: flex-start;">
            <div>
                <h1 style="margin: 0; font-size: 2.2rem;">National Water and Sewerage Authority</h1>
                <p style="font-size: 1.05rem; color: #4a8ae0; margin-top: 5px; font-weight: 600;">
                    Customer Assistance & Service Chatbot Landing Page
                </p>
            </div>
            <div>
                <span class="helmet-badge">{HELMET_SVG} System Active</span>
            </div>
        </div>
        <div class="motto-text">
            "Committed to meeting customer's needs."
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

# Core Values Section
with st.expander("🏛️ View NAWASA Core Values", expanded=False):
    st.markdown(
        """
        <div class="core-values-box">
            <div class="core-values-title">NAWASA Core Values</div>
            "Excellence in operations and service delivery, social responsibility at the community and national levels, 
            accountability at all levels to all stakeholders, innovation and creativity in operations and service delivery, 
            outreaching and networking with stakeholders and having a culture of continuous improvement and a healthy working environment."
        </div>
        """,
        unsafe_allow_html=True
    )

# ==========================================
# 8. INTERACTIVE CHAT INTERFACE
# ==========================================

st.markdown("---")

# Initialize Chat Session State
if "messages" not in st.session_state:
    st.session_state.messages = []
    # Initial localized welcome message
    welcome_msgs = {
        "en": "Hello! Welcome to NAWASA Customer Care. How can I assist you today with bills, payments, outage reports, or meter readings?",
        "gd": "Mornin/Evening! Welcome to NAWASA. How ah could help you today with your bill, water outage, pipe bust, or payment plan?",
        "es": "¡Hola! Bienvenido a Atención al Cliente de NAWASA. ¿Cómo puedo ayudarle hoy con facturas, pagos o reporte de fugas?",
        "fr": "Bonjour ! Bienvenue au Service Client de NAWASA. Comment puis-je vous aider aujourd'hui pour vos factures ou signalements de fuites ?"
    }
    st.session_state.messages.append({
        "role": "assistant",
        "content": welcome_msgs[current_lang]
    })

# Render Quick Action Pills
st.markdown("##### 💡 Suggested Questions:")
cols = st.columns(4)
btn_pressed_query = None

for i, query in enumerate(quick_queries.get(current_lang, quick_queries["en"])):
    if cols[i].button(query, key=f"quick_btn_{i}"):
        btn_pressed_query = query

# Display Chat History
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User Input Processing (via Chat Input or Quick Action Buttons)
user_prompt = st.chat_input("Ask a question about NAWASA services, bills, leaks...") or btn_pressed_query

if user_prompt:
    # Append User Message
    st.session_state.messages.append({"role": "user", "content": user_prompt})
    with st.chat_message("user"):
        st.markdown(user_prompt)

    # Generate Response
    bot_reply = get_bot_response(user_prompt, current_lang)
    
    # Append Assistant Message
    st.session_state.messages.append({"role": "assistant", "content": bot_reply})
    with st.chat_message("assistant"):
        st.markdown(bot_reply)

# ==========================================
# 9. FOOTER
# ==========================================
st.markdown("<br><hr>", unsafe_allow_html=True)
st.markdown(
    """
    <div style="text-align: center; color: #888888; font-size: 0.8rem;">
        © National Water and Sewerage Authority (NAWASA) Grenada. All rights reserved. <br>
        <span style="font-style: italic;">"Committed to meeting customer's needs."</span>
    </div>
    """,
    unsafe_allow_html=True
)
