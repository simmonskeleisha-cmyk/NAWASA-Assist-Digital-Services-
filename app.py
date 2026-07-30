import streamlit as st
import datetime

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
    /* Google Fonts Import for Halis/Parlour-Pro style typography */
    @import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700&family=Playfair+Display:ital,wght@0,600;1,400&display=swap');

    /* Color Palette Rules:
       Main Background: #FFFFFF
       Primary Accent: #0678FF
       Secondary Accent: #4A8AE0
       Highlight Accent: #FE8B02
    */

    html, body, [class*="css"] {
        font-family: 'Montserrat', sans-serif; /* Primary Font: Halis replacement */
        background-color: #FFFFFF;
        color: #1E293B;
    }

    /* Sub-font styling (Parlour Pro style) for Headings */
    h1, h2, h3, .sub-font {
        font-family: 'Playfair Display', serif;
    }

    /* Main Container Padding */
    .block-container {
        padding-top: 1.5rem;
        padding-bottom: 3rem;
        max-width: 1200px;
    }

    /* Header Banner with Soft Water Motifs */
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

    /* Construction Helmet Notification Icon Style */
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

    /* Primary Accent Cards & Buttons */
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

    /* Information Box Styling */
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

    /* Chat bubble styles */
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
""", unsafe_allow_html=p=True)

# ---------------------------------------------------------
# Session State Initialization
# ---------------------------------------------------------
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Welcome to NAWASA Customer Support! 👋 How can I assist you today with your water billing, outages, leak reports, or service connections?"}
    ]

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
        Interactive Customer Support & Service Assistant
    </p>
</div>
""", unsafe_allow_html=True)

# ---------------------------------------------------------
# Sidebar: Quick Info & Office Details
# ---------------------------------------------------------
with st.sidebar:
    st.image("https://www.nawasa.gd/templates/nawasa/images/logo.png", width=220) if False else None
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
    
    st.markdown("---")
    st.markdown("""
    <div class="alert-card">
        <strong style="color: #FE8B02;">Emergency Notice:</strong><br>
        For major main breaks or immediate outages, please dial <strong>292</strong> for 24/7 dispatch.
    </div>
    """, unsafe_allow_html=True)

# ---------------------------------------------------------
# Main Page Layout (Tabs)
# ---------------------------------------------------------
tab_chat, tab_services, tab_report, tab_about = st.tabs([
    "💬 Support Chatbot", 
    "💳 Billing & Disconnections", 
    "🚨 Outages & Maintenance", 
    "ℹ️ About NAWASA"
])

# ---------------------------------------------------------
# TAB 1: Chatbot Interface
# ---------------------------------------------------------
with tab_chat:
    st.markdown("<h2 class='sub-font' style='color: #0678FF;'>Ask NAWASA Customer Assistant</h2>", unsafe_allow_html=True)
    st.caption("Get instant answers about payments, meters, schedules, and leak reporting.")

    # Quick Topic Buttons
    col_q1, col_q2, col_q3, col_q4 = st.columns(4)
    with col_q1:
        if st.button("💳 Payment Methods"):
            st.session_state.last_prompt = "How can I pay my NAWASA bill?"
    with col_q2:
        if st.button("⚡ Disconnection Rules"):
            st.session_state.last_prompt = "When am I liable for disconnection?"
    with col_q3:
        if st.button("💧 Report a Pipe Leak"):
            st.session_state.last_prompt = "How do I report a water leak or emergency?"
    with col_q4:
        if st.button("📆 Easy Payment Plans"):
            st.session_state.last_prompt = "Can I pay my arrears in installments?"

    # Display Chat History
    chat_container = st.container()
    with chat_container:
        for msg in st.session_state.messages:
            if msg["role"] == "user":
                st.markdown(f'<div class="user-msg"><b>You:</b> {msg["content"]}</div>', unsafe_allow_html=True)
            else:
                st.markdown(f'<div class="bot-msg"><b>NAWASA Assistant:</b> {msg["content"]}</div>', unsafe_allow_html=True)

    # Chat Input Processing
    user_input = st.chat_input("Type your question here (e.g., 'What are the reconnection fees?')...")
    
    # Handle button clicks as input override
    if "last_prompt" in st.session_state and st.session_state.last_prompt:
        user_input = st.session_state.last_prompt
        st.session_state.last_prompt = None

    if user_input:
        st.session_state.messages.append({"role": "user", "content": user_input})
        
        # Knowledge Logic Engine
        query = user_input.lower()
        
        if any(w in query for w in ["pay", "payment", "where to pay", "bank", "online"]):
            response = (
                "You can pay your NAWASA bill through several options:\n"
                "* **Cash Offices:** Main Office (Carenage), Grenville Sub-Office, Gouyave Sub-Office.\n"
                "* **Cheque Drop Boxes:** Main Office (Carenage), Grenville, Dusty Highway Office.\n"
                "* **Online Banking:** Scotiabank, Republic Bank, Grenada Co-operative Bank, CIBC FirstCaribbean.\n"
                "* **Authorized Payment Centers:** Western Union offices, RBTT Bank, River Sallee Cooperative Credit Union."
            )
        elif any(w in query for w in ["disconnect", "arrears", "cutoff", "cut off", "overdue"]):
            response = (
                "Bills are due within 30 days from the bill date. "
                "An account is liable for disconnection if it has a minimum balance of **$50.00** that is at least 30 days in arrears."
            )
        elif any(w in query for w in ["reconnect", "restore", "reconnection fee"]):
            response = (
                "We understand that service interruptions can be stressful, and we apologize for any inconvenience caused.\n\n"
                "To restore service: Full payment of outstanding arrears plus the reconnection fee must be made. "
                "Please note that reconnection is **not guaranteed within 48 hours** following payment. "
                "If you are struggling with payments, you can apply for an **Easy Payment Plan** installment agreement."
            )
        elif any(w in query for w in ["leak", "burst", "emergency", "outage", "no water"]):
            response = (
                "We sincerely apologize if you are experiencing a water outage or have spotted a leak! "
                "Please report it immediately so our engineering teams can address it:\n\n"
                "* **Emergency Line (24/7):** Dial 292\n"
                "* **General Office:** (473) 440-2155\n"
                "* **WhatsApp Lines:** 405-5245 / 459-6064 / 405-9143\n"
                "* **Email:** communications@nawasa.gd"
            )
        elif any(w in query for w in ["hours", "open", "time", "location", "office"]):
            response = (
                "**General Offices:** Monday – Friday: 8:00 AM – 4:00 PM\n"
                "**Main Cash Office (Carenage):** 7:30 AM – 3:00 PM\n"
                "**Grenville & Gouyave Cash Offices:** 8:00 AM – 3:00 PM"
            )
        else:
            response = (
                "Thank you for contacting NAWASA. For specific account questions, bill estimations, or scheduled maintenance in your area, "
                "please contact our Customer Care line at **(473) 440-2155** or send a message via WhatsApp to **405-5245**. "
                "We are committed to meeting customer's needs!"
            )

        st.session_state.messages.append({"role": "assistant", "content": response})
        st.rerun()

# ---------------------------------------------------------
# TAB 2: Billing & Disconnection Policy
# ---------------------------------------------------------
with tab_services:
    st.markdown("<h3 class='sub-font' style='color: #0678FF;'>Billing, Payments & Terms</h3>", unsafe_allow_html=True)
    
    col_b1, col_b2 = st.columns(2)
    
    with col_b1:
        st.markdown("""
        <div class="info-card">
            <h4 style="color: #0678FF; margin-top:0;">Payment Channels</h4>
            <ul>
                <li><b>In-Person Cash Offices:</b> Carenage (St. George's), Grenville (St. Andrew's), Gouyave (St. John's)</li>
                <li><b>Cheque Drop Boxes:</b> Carenage, Grenville, Dusty Highway</li>
                <li><b>Online Banking Portals:</b> Scotia Bank, Republic Bank, Grenada Co-operative Bank, CIBC FirstCaribbean</li>
                <li><b>Third-Party Outlets:</b> Western Union, RBTT Bank, River Sallee Credit Union</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
        
    with col_b2:
        st.markdown("""
        <div class="info-card">
            <h4 style="color: #FE8B02; margin-top:0;">Disconnection & Reconnection Policy</h4>
            <ul>
                <li><b>Grace Period:</b> All bills are due within 30 days from bill issuance date.</li>
                <li><b>Disconnection Threshold:</b> Minimum outstanding balance of <b>$50.00</b> at 30 days in arrears.</li>
                <li><b>Reconnection Timeline:</b> Reconnection occurs after full arrears + reconnection fee payment (not guaranteed within 48 hours).</li>
                <li><b>Easy Payment Plan:</b> Customers may negotiate installment agreements to settle arrears safely.</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

# ---------------------------------------------------------
# TAB 3: Outages, Leaks & Maintenance Requests
# ---------------------------------------------------------
with tab_report:
    st.markdown("<h3 class='sub-font' style='color: #0678FF;'>Report an Issue or Request Maintenance</h3>", unsafe_allow_html=True)
    st.markdown("We sincerely apologize for any service disruptions or technical difficulties you are experiencing.")

    with st.form("report_form", clear_on_submit=True):
        st.markdown("<h4 style='color: #4A8AE0;'>Submit Incident Report</h4>", unsafe_allow_html=True)
        
        c1, c2 = st.columns(2)
        with c1:
            full_name = st.text_input("Full Name *")
            contact_num = st.text_input("Contact Phone Number *")
            account_num = st.text_input("NAWASA Account Number (Optional)")
            
        with c2:
            issue_type = st.selectbox("Issue Category *", [
                "Water Outage / Low Pressure",
                "Burst Pipe / Main Leak",
                "Meter Measuring / Repair Request",
                "Water Quality Concern",
                "Scheduled Maintenance Inquiry"
            ])
            location = st.text_input("Location / Address of Incident *")
            parish = st.selectbox("Parish", ["St. George", "St. Andrew", "St. David", "St. Patrick", "St. John", "St. Mark", "Carriacou & Petite Martinique"])

        details = st.text_area("Provide details about the issue (e.g. leak size, duration of outage)")
        
        submit = st.form_submit_button("Submit Incident Report")
        
        if submit:
            if not full_name or not contact_num or not location:
                st.error("Please fill in all required fields (*).")
            else:
                st.success("Thank you for submitting your report. Our dispatch unit has received your ticket and will process it shortly. For immediate hazards, please also call 292.")

# ---------------------------------------------------------
# TAB 4: About NAWASA (Values & Motto)
# ---------------------------------------------------------
with tab_about:
    st.markdown("<h3 class='sub-font' style='color: #0678FF;'>About the National Water & Sewerage Authority</h3>", unsafe_allow_html=True)
    st.write(
        "NAWASA is the statutory public utility body responsible for supplying safe drinking water "
        "and managing sewerage systems across Grenada, Carriacou, and Petite Martinique."
    )
    
    st.markdown("<h4 style='color: #4A8AE0;'>Our Core Values</h4>", unsafe_allow_html=True)
    
    val_col1, val_col2 = st.columns(2)
    with val_col1:
        st.markdown("""
        * **Operational Excellence:** Excellence in operations and service delivery.
        * **Social Responsibility:** Social responsibility at the community and national levels.
        * **Accountability:** Accountability at all levels to all stakeholders.
        """)
    with val_col2:
        st.markdown("""
        * **Innovation & Creativity:** Innovation and creativity in operations and service delivery.
        * **Stakeholder Engagement:** Outreaching and networking with stakeholders.
        * **Continuous Improvement:** Cultivating a culture of continuous improvement and a healthy working environment.
        """)

# ---------------------------------------------------------
# Footer with Core Motto & Mandatory Text
# ---------------------------------------------------------
st.markdown("---")
st.markdown("""
<div class="motto-banner">
    <strong>National Water and Sewerage Authority (NAWASA)</strong><br>
    <em>"Committed to meeting customer's needs."</em>
</div>
""", unsafe_allow_html=True)
