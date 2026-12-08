import streamlit as st
import pandas as pd
import plotly.express as px
from components.cards import metric_card,section_header

def render_dashboard(history):
    section_header("Security Overview","Your security analysis command center. Demo metrics are clearly separated from live session activity.")
    demo=[{"type":"URL","risk":"High"},{"type":"Email","risk":"High"},{"type":"Message","risk":"Medium"},{"type":"URL","risk":"Low"},{"type":"Message","risk":"High"},{"type":"Email","risk":"Medium"}]
    total=len(history)
    high=sum(1 for x in history if x["risk"]=="High")
    suspicious=sum(1 for x in history if x["type"] in ("Email","Message") and x["risk"] in ("High","Medium"))
    c=st.columns(4)
    with c[0]: metric_card("Session analyses",total,"LIVE THIS SESSION")
    with c[1]: metric_card("High-risk findings",high,"LIVE THIS SESSION")
    with c[2]: metric_card("Suspicious text scans",suspicious,"LIVE THIS SESSION")
    with c[3]: metric_card("Demo security index","76/100","SIMULATED REFERENCE")
    left,right=st.columns([1.15,1])
    with left:
        st.markdown('<div class="glass-panel">',unsafe_allow_html=True)
        st.subheader("Threat distribution")
        source=history if history else demo
        df=pd.DataFrame(source)
        counts=df["risk"].value_counts().rename_axis("Risk").reset_index(name="Scans")
        fig=px.bar(counts,x="Risk",y="Scans",color="Risk",template="plotly_dark",color_discrete_map={"High":"#9B7BFF","Medium":"#527BFF","Low":"#42D9E8"})
        fig.update_layout(paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",margin=dict(l=5,r=5,t=15,b=5),showlegend=False)
        st.plotly_chart(fig,use_container_width=True)
        st.caption("Uses this session's scans; sample distribution appears until you run an analysis.")
        st.markdown('</div>',unsafe_allow_html=True)
    with right:
        st.markdown('<div class="glass-panel">',unsafe_allow_html=True)
        st.subheader("Security posture")
        st.markdown('<div class="posture-number">76<span>/100</span></div><div class="progress-track"><div class="progress-fill"></div></div>',unsafe_allow_html=True)
        st.write("Reference score for the demo workspace")
        st.markdown("- Verify unexpected account alerts independently")
        st.markdown("- Never share OTPs or recovery codes")
        st.markdown("- Use unique passphrases and multi-factor authentication")
        st.markdown('</div>',unsafe_allow_html=True)
    st.markdown('<div class="glass-panel">',unsafe_allow_html=True)
    st.subheader("Recent scan activity")
    if history:
        st.dataframe(pd.DataFrame([{k:x[k] for k in ["timestamp","type","target","risk","score"]} for x in history[:8]]),use_container_width=True,hide_index=True)
    else:
        st.info("No live session activity yet. Run a scan to see results here. The charts above use clearly labelled demo data.")
    st.markdown('</div>',unsafe_allow_html=True)
