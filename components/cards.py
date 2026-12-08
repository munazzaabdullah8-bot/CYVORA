import streamlit as st
def section_header(title,subtitle):
    st.markdown(f'<div class="page-heading"><div class="eyebrow">CYVORA / WORKSPACE</div><h1>{title}</h1><p>{subtitle}</p></div>',unsafe_allow_html=True)
def metric_card(label,value,delta="SESSION METRIC"):
    st.markdown(f'<div class="metric-card"><div class="metric-label">{label}</div><div class="metric-value">{value}</div><div class="metric-foot">{delta}</div></div>',unsafe_allow_html=True)
