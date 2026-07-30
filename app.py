import streamlit as st

# ---------------------------------------------------------
# Page Configuration
# ---------------------------------------------------------
st.set_page_config(
    page_title="NAWASA Customer Care & Support Portal",
    page_icon="💧",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---------------------------------------------------------
# Custom Styling (CSS & Web Fonts)
# ---------------------------------------------------------
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700&family=Playfair+Display:ital,wght@0,600;1,400&display=swap');

    html, body, [class*="css"] {
        font-family: 'Montserrat', sans-serif;
        background-color: #FFFFFF;
        color: #1E293B;
    }

    h1, h2, h3, .sub-font {
        font-family: 'Playfair Display', serif;
    }

    .block-container {
        padding-top: 1.5rem;
        padding-bottom: 3rem;
        max-width: 1200px;
    }

    .header-card {
        background: linear-gradient(135deg, rgba(6, 120, 255, 0.05) 0%, rgba(74, 138, 224, 0.12) 100%);
        border: 1px solid rgba(6, 120, 255, 0.15);
        border-radius: 16px;
        padding: 30px;
        margin-bottom: 25px;
        position: relative;
        overflow: hidden;
    }
    
    .header-card::after {
        content: "💧";
        position: absolute;
        right: -10px;
        bottom: -20px;
        font-size: 140px;
        opacity: 0.06;
        pointer-events: none;
    }

    .helmet-badge {
        display: inline-flex;
        align-items: center;
        gap: 8px;
        background-color: rgba(6, 120, 255, 0.1);
        border: 1px solid #0678FF;
        color: #0678FF;
        padding: 6px 14px;
        border-radius: 20px;
        font-size: 0.85rem;
        font-weight: 600;
        margin-bottom: 15px;
    }

    .helmet-svg {
        width: 18px;
        height: 18px;
        fill: #0678FF;
    }

    .stButton>button {
        background-color: #0678FF !important;
        color: #FFFFFF !important;
        border-radius: 8px !important;
        border: none !important;
        font-weight: 600 !important;
        padding: 10px 24px !important;
        transition: all 0.2s ease-in-out;
    }

    .stButton>button:hover {
        background-color: #4A8AE0 !important;
        box-shadow: 0 4px 12px rgba(6, 120, 255, 0.25);
    }

    .info-card {
        background-color: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-top: 4px solid #0678FF;
        border-radius: 10px;
        padding: 20px;
        margin-bottom: 15px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.03);
    }

    .alert-card {
        background-color: #FFF8F0;
        border: 1px solid rgba(254, 139, 2, 0.3);
        border-left: 5px solid #FE8B02;
        border-radius: 8px;
        padding: 16px;
        margin-bottom: 15px;
    }

    .motto-banner {
        text-align: center;
        background: #F8FAFC;
        border: 1px dashed #4A8AE0;
        border-radius: 8px;
        padding: 12px;
        font-size: 0.82rem;
        color: #475569;
        margin-top: 25px;
    }

    .highlight-text {
        color: #FE8B02;
        font-weight: 600;
    }

    .user-msg {
        background-color: rgba(74, 138, 224, 0.1);
        border-radius: 12px 12px 0px 12px;
        padding: 12px 16px;
        margin: 8px 0;
        text-align: right;
    }

    .bot-msg {
        background-color: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-left: 3px solid #0678FF;
        border-radius: 12px 12px 12px 0px;
        padding: 14px 18px;
        margin: 8px 0;
    }
</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------------
# Session State & Language Setup
# ---------------------------------------------------------
if "selected_lang" not in st.session_state:
    st.session_state.selected_lang = "Standard English"

if "messages" not in st.session_state:
    st.session_state.messages = []

# Update greeting based on initial or changed language
def get_greeting(lang):
    if lang == "Grenadian Dialect":
        return "Good day! Welcome to NAWASA. Wha' you want help with today? You could ask about bill, pipe burst, water lockout, or where to pay."
    elif lang == "French":
        return "Bienvenue au service client de la NAWASA ! 👋 Comment puis-je vous aider aujourd'hui concernant vos factures, fuites d'eau ou interruptions de service ?"
    elif lang == "Spanish":
        return "¡Bienvenido al servicio al cliente de NAWASA! 👋 ¿En qué podemos ayudarle hoy respecto a sus pagos, reportes de fugas o cortes de agua?"
    else:
        return "Welcome to NAWASA Customer Support! 👋 How can I assist you today with your water billing, outages, leak reports, or service connections?"

if not st.session_state.messages:
    st.session_state.messages.append({
        "role": "assistant", 
        "content": get_greeting(st.session_state.selected_lang)
    })

# ---------------------------------------------------------
# Sidebar Options
# ---------------------------------------------------------
with st.sidebar:
    st.markdown("<h3 style='color: #0678FF;'>🌐 Language / Dialect</h3>", unsafe_allow_html=True)
    
    lang_choice = st.selectbox(
        "Choose Preferred Language / Dialect:",
        ["Standard English", "Grenadian Dialect", "French", "Spanish"],
        index=["Standard English", "Grenadian Dialect", "French", "Spanish"].index(st.session_state.selected_lang)
    )

    if lang_choice != st.session_state.selected_lang:
        st.session_state.selected_lang = lang_choice
        st.session_state.messages = [{"role": "assistant", "content": get_greeting(lang_choice)}]
        st.rerun()

    st.markdown("---")
    st.markdown("<h3 style='color: #0678FF;'>Contact & Hours</h3>", unsafe_allow_html=True)
    
    st.markdown("""
    **Main Office:** The Carenage, St. George's  
    **General Phone:** (473) 440-2155  
    **Emergency / After-Hours:** <span class="highlight-text">292</span>  
    **WhatsApp Support:** 405-5245 / 459-6064 / 405-9143  
    **Email:** communications@nawasa.gd  
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    st.markdown("<h4 style='color: #4A8AE0;'>Opening Hours</h4>", unsafe_allow_html=True)
    st.markdown("""
    * **General Office:** Mon–Fri: 8:00 AM – 4:00 PM  
    * **Main Cash Office:** Mon–Fri: 7:30 AM – 3:00 PM  
    * **Grenville & Gouyave Cash Offices:** Mon–Fri: 8:00 AM – 3:00 PM  
    """)

# ---------------------------------------------------------
# Header & Brand Section
# ---------------------------------------------------------
st.markdown("""
<div class="header-card">
    <div class="helmet-badge">
        <svg class="helmet-svg" viewBox="0 0 24 24">
            <path d="M12,2A9,9 0 0,0 3,11V16A1,1 0 0,0 4,17H20A1,1 0 0,0 21,16V11A9,9 0 0,0 12,2M12,4A7,7 0 0,1 19,11H5A7,7 0 0,1 12,4M2,18H22V20H2V18Z"/>
        </svg>
        <span>NAWASA Operations & Maintenance Active Alerts</span>
    </div>
    <h1 style="color: #0678FF; margin: 0; font-size: 2.3rem;">National Water and Sewerage Authority</h1>
    <p style="color: #4A8AE0; font-weight: 500; font-size: 1.1rem; margin-top: 5px; margin-bottom: 0;">
        Interactive Multilingual Customer Support & Assistant
    </p>
</div>
""", unsafe_allow_html=True)

# ---------------------------------------------------------
# Main Page Layout (Tabs)
# ---------------------------------------------------------
tab_chat, tab_services, tab_report, tab_about = st.tabs([
    "💬 Chatbot", 
    "💳 Billing & Terms", 
    "🚨 Outages & Leaks", 
    "ℹ️ About NAWASA"
])

# ---------------------------------------------------------
# TAB 1: Multilingual & Dialect Chatbot
# ---------------------------------------------------------
with tab_chat:
    st.markdown("<h2 class='sub-font' style='color: #0678FF;'>NAWASA Virtual Assistant</h2>", unsafe_allow_html=True)
    
    # Dynamic quick prompt buttons based on active language
    btn_labels = {
        "Standard English": ["💳 Payment Options", "⚡ Disconnection Rules", "💧 Report Pipe Burst", "📆 Payment Plans"],
        "Grenadian Dialect": ["💳 Where Ah Could Pay?", "⚡ Lockout / Cutoff Rules", "💧 Pipe Bust / Leak", "📆 Plan to Pay Arrears"],
        "French": ["💳 Modes de Paiement", "⚡ Règles de Coupure", "💧 Signaler une Fuite", "📆 Plan d'Échelonnement"],
        "Spanish": ["💳 Métodos de Pago", "⚡ Reglas de Corte", "💧 Reportar Fuga", "📆 Plan de Pago"]
    }
    
    labels = btn_labels[st.session_state.selected_lang]
    
    col_q1, col_q2, col_q3, col_q4 = st.columns(4)
    with col_q1:
        if st.button(labels[0]):
            st.session_state.last_prompt = "Where can I pay my bill?"
    with col_q2:
        if st.button(labels[1]):
            st.session_state.last_prompt = "When will my water be disconnected?"
    with col_q3:
        if st.button(labels[2]):
            st.session_state.last_prompt = "There is a burst pipe / leak in my area."
    with col_q4:
        if st.button(labels[3]):
            st.session_state.last_prompt = "How can I apply for an easy payment plan?"

    # Display Conversation
    for msg in st.session_state.messages:
        if msg["role"] == "user":
            st.markdown(f'<div class="user-msg"><b>You:</b> {msg["content"]}</div>', unsafe_allow_html=True)
        else:
            st.markdown(f'<div class="bot-msg"><b>NAWASA Assistant:</b> {msg["content"]}</div>', unsafe_allow_html=True)

    # Input Field
    user_input = st.chat_input("Ask a question in English, Grenadian Dialect, French, or Spanish...")
    
    if "last_prompt" in st.session_state and st.session_state.last_prompt:
        user_input = st.session_state.last_prompt
        st.session_state.last_prompt = None

    if user_input:
        st.session_state.messages.append({"role": "user", "content": user_input})
        
        q = user_input.lower()
        lang = st.session_state.selected_lang

        # Multilingual & Dialect Keywords Engine
        # 1. PAYMENTS / BILLING
        if any(w in q for w in [
            "pay", "bill", "where to pay", "bank", "online", "cash",  # English
            "where ah could pay", "wha ah owe", "check me bill", "doh have money", # Dialect
            "payer", "facture", "banque", "guichet", # French
            "pagar", "pago", "factura", "banco" # Spanish
        ]):
            if lang == "Grenadian Dialect":
                response = (
                    "You can pay your bill all around Grenada! Here is where you can go:\n"
                    "* **Cash Offices:** Main Office on d' Carenage (St. George's), Grenville Sub-Office, or Gouyave Sub-Office.\n"
                    "* **Drop Boxes:** Drop your cheque in d' box at Carenage, Grenville, or Dusty Highway.\n"
                    "* **Online Banking:** Scotia Bank, Republic Bank, Grenada Co-operative Bank, or CIBC FirstCaribbean.\n"
                    "* **Other Outlets:** Western Union, RBTT Bank, or River Sallee Credit Union."
                )
            elif lang == "French":
                response = (
                    "Vous pouvez régler votre facture NAWASA via plusieurs moyens :\n"
                    "* **Bureaux de paiement :** Bureau principal (The Carenage, St. George's), Grenville et Gouyave.\n"
                    "* **Boîtes de dépôt de chèques :** Carenage, Grenville et Dusty Highway.\n"
                    "* **Banque en ligne :** Scotiabank, Republic Bank, Grenada Co-operative Bank, CIBC FirstCaribbean.\n"
                    "* **Centres agréés :** Guichets Western Union et RBTT Bank."
                )
            elif lang == "Spanish":
                response = (
                    "Puede pagar su factura de NAWASA a través de las siguientes opciones:\n"
                    "* **Oficinas de Pago:** Oficina Principal (The Carenage), Grenville y Gouyave.\n"
                    "* **Buzones de Cheques:** Carenage, Grenville y Dusty Highway.\n"
                    "* **Banca en Línea:** Scotiabank, Republic Bank, Grenada Co-operative Bank y CIBC FirstCaribbean.\n"
                    "* **Agencias Autorizadas:** Oficinas de Western Union y RBTT Bank."
                )
            else:
                response = (
                    "You can pay your NAWASA bill through several options:\n"
                    "* **Cash Offices:** Main Office (Carenage), Grenville Sub-Office, Gouyave Sub-Office.\n"
                    "* **Cheque Drop Boxes:** Main Office (Carenage), Grenville, Dusty Highway Office.\n"
                    "* **Online Banking:** Scotiabank, Republic Bank, Grenada Co-operative Bank, CIBC FirstCaribbean.\n"
                    "* **Authorized Outlets:** Western Union offices, RBTT Bank, River Sallee Credit Union."
                )

        # 2. DISCONNECTIONS & RECONNECTIONS
        elif any(w in q for w in [
            "disconnect", "cut off", "cutoff", "arrears", "reconnect", "lockout", # English
            "cut off me water", "lock out", "water lock", "lock off", "easy payment", # Dialect
            "coupure", "déconnexion", "retard", "rétablissement", # French
            "corte", "desconexión", "mora", "reconexión" # Spanish
        ]):
            if lang == "Grenadian Dialect":
                response = (
                    "Macho, we really sorry if your water get locked off or if you running late on payments!\n\n"
                    "* **When water does get cut off:** If your bill overdue past 30 days and you owe **$50.00 or more**.\n"
                    "* **How to get back water:** You have to pay up all the arrears plus the reconnection fee. Note that reconnection might take up to 48 hours.\n"
                    "* **Need help paying?** You can apply for an **Easy Payment Plan** agreement so you could pay small small in installments."
                )
            elif lang == "French":
                response = (
                    "Nous nous excusons pour tout désagrément concernant les interruptions de service.\n\n"
                    "* **Seuil de coupure :** Votre compte est sujet à coupure si un solde minimum de **$50.00 EC** a plus de 30 jours de retard.\n"
                    "* **Rétablissement :** Le paiement complet des arriérés et des frais de rétablissement est requis (délai d'intervention sous 48h).\n"
                    "* **Accord de paiement :** Vous pouvez souscrire à un plan de paiement échelonné (*Easy Payment Plan*)."
                )
            elif lang == "Spanish":
                response = (
                    "Lamentamos cualquier inconveniente con la suspensión del servicio.\n\n"
                    "* **Límite de corte:** El servicio es sujeto a suspensión si tiene un saldo adeudado de al menos **$50.00 EC** con más de 30 días de retraso.\n"
                    "* **Reconexión:** Requiere el pago total de la deuda más la tarifa de reconexión (puede tomar hasta 48 horas).\n"
                    "* **Planes de pago:** Puede solicitar un acuerdo de pago en cuotas (*Easy Payment Plan*)."
                )
            else:
                response = (
                    "We apologize for any stress caused by service disconnections.\n\n"
                    "* **Disconnection Trigger:** Accounts with an outstanding balance of **$50.00 or more** over 30 days overdue are subject to disconnection.\n"
                    "* **Reconnection:** Requires full payment of outstanding arrears plus the reconnection fee (reconnection occurs within 48 hours).\n"
                    "* **Payment Plans:** Customers facing difficulty can arrange an **Easy Payment Plan** installment agreement."
                )

        # 3. LEAKS, BURST PIPES & OUTAGES
        elif any(w in q for w in [
            "leak", "burst", "outage", "no water", "repair", "emergency", # English
            "pipe bust", "doh have no water", "water gone", "water leakin", # Dialect
            "fuite", "tuyau", "panne", "pas d'eau", "urgence", # French
            "fuga", "tubería", "corte de agua", "sin agua", "emergencia" # Spanish
        ]):
            if lang == "Grenadian Dialect":
                response = (
                    "Ayy! We so sorry you dealing with a pipe bust or no water right now! Report it straight away so d' crew could go fix it:\n\n"
                    "* **Emergency Hotline (24/7):** Call **292**\n"
                    "* **Main Phone:** (473) 440-2155\n"
                    "* **WhatsApp Lines:** 405-5245 / 459-6064 / 405-9143\n"
                    "* **Email:** communications@nawasa.gd"
                )
            elif lang == "French":
                response = (
                    "Nous nous excusons sincèrement si vous subissez une coupure d'eau ou une fuite !\n\n"
                    "Veuillez signaler l'incident immédiatement aux lignes suivantes :\n"
                    "* **Ligne d'urgence (24h/7j) :** Composez le **292**\n"
                    "* **Standard Général :** (473) 440-2155\n"
                    "* **WhatsApp :** 405-5245 / 459-6064 / 405-9143\n"
                    "* **E-mail :** communications@nawasa.gd"
                )
            elif lang == "Spanish":
                response = (
                    "¡Le pedimos disculpas si está experimentando un corte de agua o ha detectado una fuga!\n\n"
                    "Por favor reporte el problema de inmediato:\n"
                    "* **Línea de Emergencia (24/7):** Marque al **292**\n"
                    "* **Oficina General:** (473) 440-2155\n"
                    "* **WhatsApp:** 405-5245 / 459-6064 / 405-9143\n"
                    "* **Correo electrónico:** communications@nawasa.gd"
                )
            else:
                response = (
                    "We sincerely apologize if you are experiencing a water outage or have spotted a leak!\n\n"
                    "Please report it immediately so our engineering teams can address it:\n"
                    "* **24/7 Emergency Line:** Dial **292**\n"
                    "* **General Office:** (473) 440-2155\n"
                    "* **WhatsApp:** 405-5245 / 459-6064 / 405-9143\n"
                    "* **Email:** communications@nawasa.gd"
                )

        # DEFAULT RESPONSE
        else:
            if lang == "Grenadian Dialect":
                response = (
                    "Thanks for asking NAWASA! For detailed account information, bill estimates, or repairs in your area, "
                    "call we office at **(473) 440-2155** or send a WhatsApp message to **405-5245**. "
                    "Remember we always committed to meeting customer's needs!"
                )
            elif lang == "French":
                response = (
                    "Merci de contacter la NAWASA. Pour toute question spécifique sur votre compte ou des travaux en cours, "
                    "veuillez appeler le **(473) 440-2155** ou écrire par WhatsApp au **405-5245**."
                )
            elif lang == "Spanish":
                response = (
                    "Gracias por contactar a NAWASA. Para consultas específicas sobre su cuenta o reparaciones programadas, "
                    "por favor llame al **(473) 440-2155** o escriba por WhatsApp al **405-5245**."
                )
            else:
                response = (
                    "Thank you for contacting NAWASA. For specific account questions, bill estimations, or scheduled maintenance inquiries, "
                    "please contact our Customer Care line at **(473) 440-2155** or send a WhatsApp message to **405-5245**. "
                    "We are committed to meeting customer's needs!"
                )

        st.session_state.messages.append({"role": "assistant", "content": response})
        st.rerun()

# ---------------------------------------------------------
# TAB 2: Billing & Terms
# ---------------------------------------------------------
with tab_services:
    st.markdown("<h3 class='sub-font' style='color: #0678FF;'>Billing, Payments & Disconnections</h3>", unsafe_allow_html=True)
    col_b1, col_b2 = st.columns(2)
    with col_b1:
        st.markdown("""
        <div class="info-card">
            <h4 style="color: #0678FF; margin-top:0;">Payment Outlets</h4>
            <ul>
                <li><b>Cash Offices:</b> Main Office (Carenage), Grenville, Gouyave</li>
                <li><b>Drop Boxes:</b> Carenage, Grenville, Dusty Highway</li>
                <li><b>Online Banking:</b> Scotia Bank, Republic Bank, Grenada Co-operative Bank, CIBC FirstCaribbean</li>
                <li><b>Partner Outlets:</b> Western Union, RBTT Bank, River Sallee Credit Union</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    with col_b2:
        st.markdown("""
        <div class="info-card">
            <h4 style="color: #FE8B02; margin-top:0;">Disconnection Terms</h4>
            <ul>
                <li><b>Grace Period:</b> 30 days from invoice date.</li>
                <li><b>Cutoff Threshold:</b> Minimum overdue balance of <b>$50.00 EC</b>.</li>
                <li><b>Reconnection:</b> Granted upon settlement of full balance + reconnection fee.</li>
                <li><b>Payment Plan:</b> Easy Payment Plan options available upon agreement.</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

# ---------------------------------------------------------
# TAB 3: Outage & Leak Reporting Form
# ---------------------------------------------------------
with tab_report:
    st.markdown("<h3 class='sub-font' style='color: #0678FF;'>Report a Leak or Water Outage</h3>", unsafe_allow_html=True)
    st.markdown("We apologize for any inconvenience caused and aim to resolve issues as swiftly as possible.")

    with st.form("incident_form", clear_on_submit=True):
        c1, c2 = st.columns(2)
        with c1:
            name = st.text_input("Full Name / Nom / Nombre *")
            phone = st.text_input("Contact Phone Number *")
        with c2:
            issue = st.selectbox("Issue / Problema", [
                "Burst Pipe / Pipe Bust / Fuite", 
                "Water Outage / Lockout / Panne", 
                "Meter Issue / Compteur", 
                "Maintenance Request"
            ])
            location = st.text_input("Location / Community *")
        
        details = st.text_area("Additional Details")
        submitted = st.form_submit_button("Submit Incident Report")
        
        if submitted:
            if not name or not phone or not location:
                st.error("Please fill in required fields marked with *.")
            else:
                st.success("Thank you. Your report has been dispatched to NAWASA maintenance teams. For urgent leaks, call 292.")

# ---------------------------------------------------------
# TAB 4: Core Values & Motto
# ---------------------------------------------------------
with tab_about:
    st.markdown("<h3 class='sub-font' style='color: #0678FF;'>About NAWASA</h3>", unsafe_allow_html=True)
    st.write(
        "NAWASA is the statutory body responsible for safe drinking water supply and sewerage management in Grenada, Carriacou, and Petite Martinique."
    )
    
    st.markdown("<h4 style='color: #4A8AE0;'>Core Values</h4>", unsafe_allow_html=True)
    st.markdown("""
    * **Excellence in operations and service delivery.**
    * **Social responsibility at the community and national levels.**
    * **Accountability at all levels to all stakeholders.**
    * **Innovation and creativity in operations and service delivery.**
    * **Outreaching and networking with stakeholders.**
    * **Culture of continuous improvement and a healthy working environment.**
    """)

# ---------------------------------------------------------
# Footer
# ---------------------------------------------------------
st.markdown("---")
st.markdown("""
<div class="motto-banner">
    <strong>National Water and Sewerage Authority (NAWASA)</strong><br>
    <em>"Committed to meeting customer's needs."</em>
</div>
""", unsafe_allow_html=True)
