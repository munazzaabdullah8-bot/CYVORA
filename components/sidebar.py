import streamlit as st
PAGES=["Overview","URL Threat Scanner","Email Phishing Analyzer","Scam Message Detector","Password Security","Threat Intelligence","Security Reports","Settings"]
ICONS=["◫","⌁","✉","▤","◈","⌘","▧","⚙"]
def render_sidebar(history):
    with st.sidebar:
        st.markdown('<div class="side-brand"><span class="brand-symbol">◈</span><div><b>CYVORA</b><small>SECURITY INTELLIGENCE</small></div></div>',unsafe_allow_html=True)
        st.markdown('<div class="side-caption">WORKSPACE</div>',unsafe_allow_html=True)
        current=st.session_state.get("page","Overview")
        try: idx=PAGES.index(current)
        except ValueError: idx=0
        page=st.radio("Navigation",PAGES,index=idx,format_func=lambda x:f"{ICONS[PAGES.index(x)]}   {x}",label_visibility="collapsed")
        st.markdown('<div class="side-bottom"><div class="status-dot"></div> Systems operational<br><small>DEMO ENVIRONMENT</small></div>',unsafe_allow_html=True)
        st.caption(f"{len(history)} analyses this session")
        if st.button("Log out",use_container_width=True):
            st.session_state.authenticated=False
            st.rerun()
    return page
