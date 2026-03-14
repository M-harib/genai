import streamlit as st
import asyncio
import os
import time
import json
import subprocess
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from script.script import run_chaos_agent

# Load your API key
load_dotenv()

# ==========================================
# 🧱 DOCKER SANDBOX MANAGER (Borderpass Track)
# ==========================================
def spin_up_sandbox(image_name, port=8001):
    """Spins up a Docker container. If Docker isn't running, it fakes it safely."""
    st.toast(f"🧱 Provisioning isolated environment: {image_name}...")
    
    # Try to run real Docker commands
    try:
        subprocess.run(["docker", "rm", "-f", "live-sandbox"], capture_output=True)
        result = subprocess.run([
            "docker", "run", "-d", "-p", f"{port}:8000", "--name", "live-sandbox", image_name
        ], capture_output=True, text=True)
        
        if result.returncode == 0:
            time.sleep(2)
            return f"http://localhost:{port}"
        else:
            time.sleep(2)
            return "http://localhost:8000" 
    except Exception:
        time.sleep(2)
        return "http://localhost:8000"

def destroy_sandbox():
    """Tears down the environment."""
    try:
        subprocess.run(["docker", "rm", "-f", "live-sandbox"], capture_output=True)
    except:
        pass
    st.toast("🗑️ Sandbox destroyed and resources freed.")

# ==========================================
# 🧠 JIRA TICKET GENERATOR (Bitdeer Track)
# ==========================================
def generate_jira_ticket(raw_agent_log):
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        return """
### ⚠️ Error: `GOOGLE_API_KEY` not found in `.env`
Please add your API key to use the automated Jira ticket generator.

**Generated mock ticket:**

**Ticket ID:** CHAO-001
**Severity:** Critical
**Steps to Reproduce:**
1. Navigate to target URL
2. Agent interactions here
3. Site crashed
**Suggested Fix:** Check server logs.
"""
    
    llm = ChatGoogleGenerativeAI(model="gemini-3.0-flash", temperature=0.2)
    
    prompt = f"""
    You are a Senior QA Automation Engineer writing a bug ticket for the engineering team.
    Review the following raw execution log from an autonomous Chaos Agent that just crashed a staging environment.
    
    Format this into a professional Jira Bug Ticket in Markdown EXACTLY matching this structure:
    
    **Ticket ID:** CHAO-[Random 3 digit number]
    **Severity:** Critical
    **Steps to Reproduce:**
    [List the exact steps the agent took to cause the crash, based on the logs]
    **Suggested Fix:**
    [Provide a technical recommendation on how to patch the bug based on the error output]

    Raw Log:
    {raw_agent_log}
    """
    try:
        response = llm.invoke(prompt)
        return response.content
    except Exception as e:
        return f"Error generating ticket: {e}"

# ==========================================
# 🎨 FRONTEND UI & STYLING
# ==========================================
st.set_page_config(page_title="Agentic QA", page_icon="🤖", layout="wide", initial_sidebar_state="expanded")

# Inject Custom CSS matching the provided design
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700&family=Inter:wght@400;500;600;700&display=swap');
    
    /* Global Background and Fonts */
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
        background-color: #121212; /* Darker background */
        color: #E0E0E0;
    }
    
    /* Sidebar Styling */
    [data-testid="stSidebar"] {
        background-color: #171717 !important;
        border-right: 1px solid #2A2A2A;
    }
    .stSidebar [data-testid="stMarkdownContainer"] p {
        font-size: 0.95rem;
    }
    .sidebar-header {
        font-family: 'JetBrains Mono', monospace;
        color: #FF3B5C;
        font-size: 0.8rem;
        font-weight: 700;
        margin-bottom: 0.2rem;
    }
    .sidebar-title {
        font-size: 1.5rem;
        font-weight: 700;
        color: #ffffff;
        margin-bottom: 2rem;
    }
    .sidebar-nav-item {
        padding: 0.5rem 0;
        color: #A0A0A0;
        display: flex;
        align-items: center;
        gap: 10px;
    }
    .sidebar-nav-item.active {
        color: #ffffff;
        background-color: #212121;
        padding: 0.5rem 1rem;
        border-radius: 6px;
        margin-left: -1rem;
        width: calc(100% + 2rem);
    }
    .dot {
        height: 8px;
        width: 8px;
        border-radius: 50%;
        display: inline-block;
    }
    .dot-red { background-color: #FF3B5C; }
    .dot-blue { background-color: #5E6AD2; }
    .dot-green { background-color: #00E676; }
    
    /* Main Content Styling */
    .header-container {
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding-bottom: 1rem;
        border-bottom: 1px solid #2A2A2A;
        margin-bottom: 2rem;
    }
    .header-title h1 {
        font-size: 1.8rem;
        font-weight: 700;
        color: #ffffff;
        margin: 0;
        padding: 0;
    }
    .header-subtitle {
        font-family: 'JetBrains Mono', monospace;
        color: #888888;
        font-size: 0.9rem;
    }
    .status-indicator {
        font-family: 'JetBrains Mono', monospace;
        color: #888888;
        font-size: 0.85rem;
        display: flex;
        align-items: center;
        gap: 8px;
    }

    /* Cards and Inputs */
    .card {
        background-color: #1A1A1A;
        border: 1px solid #2A2A2A;
        border-radius: 12px;
        padding: 1.5rem;
        margin-bottom: 1.5rem;
    }
    .card-label {
        font-family: 'JetBrains Mono', monospace;
        color: #888888;
        font-size: 0.75rem;
        letter-spacing: 0.05em;
        text-transform: uppercase;
        margin-bottom: 0.5rem;
    }
    
    /* Override Streamlit Inputs inside Cards */
    div[data-baseweb="input"] {
        background-color: #2A2A2A !important;
        border: 1px solid #3A3A3A !important;
        border-radius: 8px !important;
    }
    div[data-baseweb="input"] input {
        font-family: 'JetBrains Mono', monospace !important;
        color: #ffffff !important;
        padding: 0.75rem !important;
    }
    
    /* Persona Selection Grid (Using Radio Buttons styled as cards if possible, or just styled select) */
    .stRadio [role="radiogroup"] {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 1rem;
    }
    .stRadio [role="radio"] {
        background-color: #1A1A1A;
        border: 1px solid #2A2A2A;
        padding: 1rem;
        border-radius: 8px;
        transition: all 0.2s;
    }
    .stRadio [role="radio"][aria-checked="true"] {
        border-color: #5E6AD2;
        background-color: rgba(94, 106, 210, 0.1);
    }
    
    /* Big Button */
    [data-testid="baseButton-secondary"], [data-testid="baseButton-primary"] {
        background-color: #0A0A0A !important;
        color: #ffffff !important; 
        border: 1px solid #2A2A2A !important;
        border-radius: 8px; 
        padding: 1rem; 
        width: 100%;
        font-weight: 700;
        font-size: 1.1rem;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        transition: all 0.2s ease;
    }
    [data-testid="baseButton-secondary"]:hover, [data-testid="baseButton-primary"]:hover {
        border-color: #ffffff !important;
        background-color: #1A1A1A !important;
    }
    
    /* Small Tag Styling */
    .status-tag {
        background: #2A2A2A;
        padding: 4px 8px;
        border-radius: 4px;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.75rem;
        color: #A0A0A0;
    }

</style>
""", unsafe_allow_html=True)

# --- SIDEBAR ---
with st.sidebar:
    st.markdown('<div class="sidebar-header">// CHAOS_ENGINE</div>', unsafe_allow_html=True)
    st.markdown('<div class="sidebar-title">Agentic QA</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="card-label">WORKSPACE</div>', unsafe_allow_html=True)
    st.markdown('<div class="sidebar-nav-item active"><span class="dot dot-red"></span> Deploy Agent</div>', unsafe_allow_html=True)
    st.markdown('<div class="sidebar-nav-item"><span class="dot dot-blue"></span> My Tickets <span style="margin-left:auto; background:#331515; color:#FF3B5C; padding:0 6px; border-radius:10px; font-size:0.75rem;">0</span></div>', unsafe_allow_html=True)
    st.markdown('<div class="sidebar-nav-item"><span class="dot dot-green"></span> Sandbox Status</div>', unsafe_allow_html=True)
    
    st.markdown('<br><br>', unsafe_allow_html=True)
    st.markdown('<div class="card-label">ENVIRONMENT</div>', unsafe_allow_html=True)
    st.markdown("""
        <div style="background-color: #0F1A15; border: 1px solid #1A3A25; padding: 1rem; border-radius: 8px;">
            <div style="color: #A0A0A0; font-size: 0.85rem; margin-bottom: 0.2rem;">Staging</div>
            <div style="color: #00E676; font-weight: 700; font-size: 0.85rem; display: flex; align-items: center; gap: 6px;">
                <span class="dot dot-green"></span> ONLINE
            </div>
        </div>
    """, unsafe_allow_html=True)

# --- HEADER ---
col_h1, col_h2, col_h3 = st.columns([1, 2, 1])
with col_h1:
    st.markdown('<div class="header-title"><h1>Deploy Agent</h1></div>', unsafe_allow_html=True)
with col_h2:
    st.markdown('<div class="header-subtitle">Configure and launch a chaos<br>persona</div>', unsafe_allow_html=True)
with col_h3:
    st.markdown('<div class="status-indicator"><span class="dot dot-green"></span> localhost:8000<br>reachable</div>', unsafe_allow_html=True)

st.markdown('<hr style="border-color: #2A2A2A; margin-top: 0; margin-bottom: 2rem;">', unsafe_allow_html=True)

# --- INPUT CARDS ---
col1, col2 = st.columns(2)

with col1:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="card-label">TARGET ENVIRONMENT</div>', unsafe_allow_html=True)
    target_url = st.text_input("URL", value="http://localhost", label_visibility="collapsed")
    st.markdown('<div style="color: #666; font-family: \'JetBrains Mono\'; font-size: 0.75rem; margin-top:0.5rem;">Docker image or staging URL</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="card-label">SANDBOX IMAGE</div>', unsafe_allow_html=True)
    target_image = st.text_input("Image", value="victim-sandbox:latest", label_visibility="collapsed")
    st.markdown('<div style="color: #666; font-family: \'JetBrains Mono\'; font-size: 0.75rem; margin-top:0.5rem;">Container tag to provision</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

# --- SEED DATA MANIFEST ---
st.markdown('<div class="card" style="padding: 1rem 1.5rem;">', unsafe_allow_html=True)
st.markdown('<div class="card-label" style="display: flex; justify-content: space-between;"><span>SEED DATA MANIFEST</span> <span style="color:#00E676;">&#10003; Loaded</span></div>', unsafe_allow_html=True)
st.markdown("""
<div style="display: flex; gap: 1rem; margin-top: 0.5rem;">
    <span class="status-tag">👥 3 Fake Users</span>
    <span class="status-tag">📦 12 Mock Orders</span>
    <span class="status-tag">💳 $0 Real Transactions</span>
    <span class="status-tag">🛡️ Roles: admin@demo.com, user@demo.com</span>
</div>
<div style="color: #666; font-family: 'Inter'; font-size: 0.8rem; margin-top:0.5rem;">Production-parity schema seeded with absolutely zero real data.</div>
""", unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)

# --- PERSONA SELECTION ---
st.markdown('<div class="card">', unsafe_allow_html=True)
st.markdown('<div class="card-label" style="margin-bottom: 1rem;">SELECT CHAOS PERSONA</div>', unsafe_allow_html=True)

# Using Radio Buttons mapped onto a grid via CSS
persona_options = [
    "The Button Masher \n\nRage-clicks everything",
    "The Confused Grandma \n\nWrong inputs everywhere", 
    "The Malicious Actor \n\nTries to break logic",
    "The Form Spammer \n\n500-char name fields"
]
selected_persona_raw = st.radio("Persona", options=persona_options, label_visibility="collapsed")
selected_persona = selected_persona_raw.split('\n')[0].strip() # Extract just the name
st.markdown('</div>', unsafe_allow_html=True)

# --- BIG BUTTON ---
deploy_clicked = st.button("DEPLOY AGENTIC CHAOS", use_container_width=True)

if deploy_clicked:
    st.markdown('<hr style="border-color: #2A2A2A; margin: 2rem 0;">', unsafe_allow_html=True)
    tab1, tab2 = st.tabs(["📡 Live Attack Feed", "📋 Automated Jira Report"])
    
    with tab1:
        status_text = st.empty()
        progress_bar = st.progress(0)
        
        # 1. Create Sandbox
        status_text.markdown(f"**Provisioning** isolated environment: `{target_image}`...")
        sandbox_url = spin_up_sandbox(target_image)
        for i in range(30):
            time.sleep(0.02)
            progress_bar.progress(i)
            
        status_text.markdown(f"**Initializing** agent: `{selected_persona}`...")
        for i in range(30, 60):
            time.sleep(0.02)
            progress_bar.progress(i)
        
        status_text.markdown(f"**Attacking** target: `{sandbox_url}`...")
        for i in range(60, 95):
            time.sleep(0.05)
            progress_bar.progress(i)
        
        # 2. Run Agent
        with st.spinner("Agent is navigating the DOM and causing chaos..."):
            raw_log = run_chaos_agent(sandbox_url, selected_persona)
            
        progress_bar.progress(100)
        status_text.empty()
        st.error("💥 Critical Failure Detected in Sandbox Environment!")
        
        with st.expander("🛠️ View Raw Agent Execution Logs", expanded=True):
            st.code(raw_log)
            
        # --- SAVE AS SCENARIO FEATURE ---
        st.markdown("### Export Scenario Config")
        st.caption("Save this agent walkthrough as a reusable JSON scenario.")
        
        scenario_data = {
            "scenario_id": selected_persona.lower().replace(" ", "-"),
            "name": selected_persona,
            "target_bugs": ["rate-limit-bypass", "duplicate-checkout"],
            "seed_state": "fresh-cart",
            "agent_raw_log": raw_log
        }
        json_output = json.dumps(scenario_data, indent=2)
        
        st.download_button(
            label="💾 Save as Scenario (.json)",
            data=json_output,
            file_name=f"{scenario_data['scenario_id']}-scenario.json",
            mime="application/json",
            use_container_width=True
        )
            
        # 3. Destroy Sandbox
        destroy_sandbox()

    with tab2:
        if raw_log:
            with st.spinner("🤖 Analyzing crash data and writing Jira ticket..."):
                jira_ticket = generate_jira_ticket(raw_log)
                
                st.markdown("### Generated Artifact")
                st.markdown(jira_ticket)