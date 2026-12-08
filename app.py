import streamlit as st
import pandas as pd
from datetime import datetime
from pathlib import Path

from components.sidebar import render_sidebar
from components.dashboard import render_dashboard
from components.cards import metric_card, section_header
from modules.url_scanner import analyze_url
from modules.email_analyzer import analyze_email
from modules.scam_detector import analyze_message
from modules.password_checker import assess_password
from modules.threat_intelligence import get_intelligence
from modules.reports import build_pdf_report

st.set_page_config(page_title="CYVORA | Digital Threat Intelligence", page_icon="🛡️", layout="wide", initial_sidebar_state="expanded")

BASE_DIR = Path(__file__).parent
CSS_PATH = BASE_DIR / "assets" / "styles.css"
if CSS_PATH.exists():
    st.markdown(f"<style>{CSS_PATH.read_text(encoding='utf-8')}</style>", unsafe_allow_html=True)

def init_state():
    defaults = {"authenticated": False, "page": "Overview", "history": [], "demo_mode": True}
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value

init_state()

def add_scan(kind, target, result):
    item = {"timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "type": kind, "target": target[:180], "risk": result.get("risk", "Unknown"), "score": result.get("score", 0), "result": result}
    st.session_state.history.insert(0, item)
    st.session_state.history = st.session_state.history[:200]

def render_login():
    st.markdown("""
    <div class="login-wrap">
      <div class="eyebrow">DIGITAL DEFENCE • THREAT INTELLIGENCE</div>
      <div class="brand-mark">◈</div>
      <h1 class="hero-title">See the Threat.<br><span>Stop the Risk.</span></h1>
      <p class="hero-copy">A focused security workspace to inspect suspicious links, messages and digital signals before they become a bigger problem.</p>
      <div class="login-tags"><span>URL analysis</span><span>Phishing signals</span><span>Local password checks</span></div>
    </div>
    """, unsafe_allow_html=True)
    with st.container():
        st.markdown('<div class="glass-panel login-panel">', unsafe_allow_html=True)
        st.subheader("Enter your security workspace")
        st.caption("Competition demo access — no account or personal information required.")
        if st.button("Launch CYVORA workspace  →", type="primary", use_container_width=True):
            st.session_state.authenticated = True
            st.rerun()
        st.markdown('<div class="tiny-note">DEMO ENVIRONMENT · ANALYSIS RUNS LOCALLY</div></div>', unsafe_allow_html=True)

def render_url():
    section_header("URL Threat Scanner", "Inspect a link's structure and common risk signals. CYVORA never opens the submitted URL.")
    with st.container():
        st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
        url = st.text_input("URL to inspect", placeholder="https://example.com/account/verify", key="url_input")
        c1, c2 = st.columns([1, 4])
        with c1:
            run = st.button("Analyze URL", type="primary", use_container_width=True)
        with c2:
            st.caption("Privacy-first: structural checks only. No browsing, DNS lookup or external submission.")
        if run:
            result = analyze_url(url)
            if result.get("error"):
                st.error(result["error"])
            else:
                add_scan("URL", url, result)
                show_result(result)
        st.markdown('</div>', unsafe_allow_html=True)
    with st.expander("Try a demo scenario"):
        if st.button("Load a suspicious-looking demo URL"):
            st.session_state.url_input = "http://secure-account-check.example-login.test/verify?session=123"
            st.rerun()

def render_text_analyzer(kind):
    if kind == "Email Phishing Analyzer":
        title, desc, label, placeholder, fn = "Email Phishing Analyzer", "Identify language and structure commonly associated with phishing attempts.", "Email content", "Paste the email text here…", analyze_email
    else:
        title, desc, label, placeholder, fn = "Scam Message Detector", "Review SMS, WhatsApp and social messages for common scam indicators.", "Message content", "Paste the SMS or WhatsApp message here…", analyze_message
    section_header(title, desc)
    with st.container():
        st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
        content = st.text_area(label, height=210, placeholder=placeholder, key=f"{kind}_input")
        a, b = st.columns([1, 4])
        with a:
            run = st.button("Analyze content", type="primary", use_container_width=True, key=f"{kind}_run")
        with b:
            st.caption("Text is analyzed in this app session; it is not sent to a third-party AI service.")
        if run:
            result = fn(content)
            if result.get("error"):
                st.error(result["error"])
            else:
                add_scan("Email" if "Email" in kind else "Message", content, result)
                show_result(result)
        st.markdown('</div>', unsafe_allow_html=True)
    with st.expander("Load a Pakistan-focused demo example"):
        sample = ("Dear customer, your bank account will be blocked today. Share your OTP immediately to verify your account and receive a refund."
                  if "Email" not in kind else
                  "Congratulations! You have won a cash prize. Pay a small processing fee now and send your CNIC and bank OTP to claim it.")
        if st.button("Use demo text", key=f"{kind}_demo"):
            st.session_state[f"{kind}_input"] = sample
            st.rerun()

def show_result(result):
    risk = result.get("risk", "Unknown")
    cls = risk.lower()
    st.markdown(f'<div class="result-banner {cls}"><div><div class="result-label">ASSESSMENT</div><div class="result-risk">{risk} risk</div></div><div class="result-score">{result.get("score", 0)}<small>/100<br>security score</small></div></div>', unsafe_allow_html=True)
    if result.get("summary"):
        st.write(result["summary"])
    indicators = result.get("indicators", [])
    if indicators:
        st.markdown("**Signals detected**")
        for item in indicators:
            if isinstance(item, dict):
                st.markdown(f"- **{item.get('name','Signal')}** — {item.get('detail','')}")
            else:
                st.markdown(f"- {item}")
    else:
        st.success("No indicators from this rule set were detected. This is not proof that the content is safe.")
    if result.get("recommendations"):
        st.markdown("**Recommended next steps**")
        for rec in result["recommendations"]:
            st.markdown(f"- {rec}")
    st.caption("CYVORA uses explainable heuristic checks. Results are indicative, not a guarantee or a substitute for professional security review.")

def render_password():
    section_header("Password Security Center", "Check password quality locally. The entered password is never saved in scan history or sent to a service.")
    with st.container():
        st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
        show = st.checkbox("Show password while typing", value=False)
        pwd = st.text_input("Password to assess", type="default" if show else "password", placeholder="Enter a test password", key="pwd_input")
        st.caption("For privacy, use a sample password rather than one you currently use on an important account.")
        if st.button("Assess password", type="primary"):
            result = assess_password(pwd)
            if result.get("error"):
                st.error(result["error"])
            else:
                st.markdown(f'<div class="result-banner {result["risk"].lower()}"><div><div class="result-label">PASSWORD QUALITY</div><div class="result-risk">{result["strength"]}</div></div><div class="result-score">{result["score"]}<small>/100<br>strength score</small></div></div>', unsafe_allow_html=True)
                for item in result["checks"]:
                    st.markdown(("✓ " if item["passed"] else "• ") + item["label"])
                st.markdown("**Suggestions**")
                for rec in result["recommendations"]:
                    st.markdown(f"- {rec}")
                st.caption("Password content is processed in memory for this calculation only and is not added to history.")
        st.markdown('</div>', unsafe_allow_html=True)

def render_intelligence():
    section_header("Threat Intelligence Center", "Awareness briefings and simulated trend data for the competition demo.")
    data = get_intelligence()
    a, b = st.columns(2)
    with a:
        st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
        st.subheader("Current threat themes")
        for x in data["alerts"]:
            st.markdown(f'**{x["severity"]} · {x["title"]}**')
            st.caption(x["description"])
        st.markdown('</div>', unsafe_allow_html=True)
    with b:
        st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
        st.subheader("Threat category mix")
        import plotly.express as px
        df = pd.DataFrame(data["distribution"])
        fig = px.pie(df, names="category", values="share", hole=.68, template="plotly_dark")
        fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", margin=dict(l=5,r=5,t=10,b=5), legend=dict(orientation="h",y=-.15))
        st.plotly_chart(fig, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
    st.info("All threat themes and percentages on this page are simulated educational data, not live threat feeds.")

def render_reports():
    section_header("Security Reports", "Review this session's analysis history and export a concise PDF summary.")
    history = st.session_state.history
    if not history:
        st.info("No scans yet. Run a URL, email or message analysis to populate this report.")
        return
    df = pd.DataFrame([{k: x[k] for k in ["timestamp","type","target","risk","score"]} for x in history])
    c1, c2 = st.columns(2)
    with c1:
        types = ["All"] + sorted(df["type"].unique().tolist())
        selected = st.selectbox("Filter by analysis type", types)
    with c2:
        risks = ["All"] + sorted(df["risk"].unique().tolist())
        selected_risk = st.selectbox("Filter by risk level", risks)
    filtered = df.copy()
    if selected != "All": filtered = filtered[filtered["type"] == selected]
    if selected_risk != "All": filtered = filtered[filtered["risk"] == selected_risk]
    st.dataframe(filtered, use_container_width=True, hide_index=True)
    pdf = build_pdf_report(history)
    st.download_button("Download PDF report", data=pdf, file_name="cyvora-security-report.pdf", mime="application/pdf", type="primary")
    st.download_button("Download CSV history", data=filtered.to_csv(index=False).encode("utf-8"), file_name="cyvora-scan-history.csv", mime="text/csv")

def render_settings():
    section_header("Workspace Settings", "Manage the current demo session.")
    st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
    st.toggle("Demo environment", value=True, disabled=True, help="The current build uses local demo data and heuristic analysis.")
    st.write(f"Scans retained in this browser session: **{len(st.session_state.history)}**")
    if st.button("Clear session scan history"):
        st.session_state.history = []
        st.success("Session scan history cleared.")
        st.rerun()
    st.caption("History is session-only. It is not persisted to a database.")
    st.markdown('</div>', unsafe_allow_html=True)

if not st.session_state.authenticated:
    render_login()
    st.stop()

page = render_sidebar(st.session_state.history)
st.session_state.page = page
if page == "Overview":
    render_dashboard(st.session_state.history)
elif page == "URL Threat Scanner":
    render_url()
elif page in ("Email Phishing Analyzer", "Scam Message Detector"):
    render_text_analyzer(page)
elif page == "Password Security":
    render_password()
elif page == "Threat Intelligence":
    render_intelligence()
elif page == "Security Reports":
    render_reports()
elif page == "Settings":
    render_settings()
