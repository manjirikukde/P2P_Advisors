import streamlit as st
import plotly.graph_objects as go

def show():
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown("""<div class="metric-card"><h2>1,00,000</h2><p>Loans Analysed</p></div>""", unsafe_allow_html=True)
    with col2:
        st.markdown("""<div class="metric-card"><h2>20.0%</h2><p>Overall Default Rate</p></div>""", unsafe_allow_html=True)
    with col3:
        st.markdown("""<div class="metric-card"><h2>85.2%</h2><p>XGBoost ROC-AUC</p></div>""", unsafe_allow_html=True)
    with col4:
        st.markdown("""<div class="metric-card"><h2>−1.15</h2><p>P2P Grade A Sharpe</p></div>""", unsafe_allow_html=True)

    st.markdown("---")

    col_l, col_r = st.columns([1.2, 1])

    with col_l:
        st.markdown("### 🎯 What This Tool Does")
        st.markdown("""
This application is built on a capstone research project that analysed **1,00,000 real LendingClub P2P loans**.

It answers the most important question for a wealth manager:

> **"Should I recommend P2P lending for my HNI client's fixed-income portfolio — and how much?"**

**The tool has 5 sections:**

| Section | What It Does |
|---|---|
| 📝 Risk Questionnaire | 10-question financial risk assessment |
| 💼 Portfolio Recommendation | Data-driven P2P allocation advice |
| 🔍 Loan Screener | Check if a specific loan is worth investing |
| 📊 Research Dashboard | Full analysis from the capstone study |
| 🇮🇳 India P2P Context | Indian platforms vs LendingClub findings |
        """)

    with col_r:
        st.markdown("### 🔑 Key Research Findings")

        st.markdown("""<div class="finding-box">
        <b>Finding 1:</b> All P2P grades have <b>negative Sharpe Ratios</b> vs Indian FD rate of 6.8%
        </div>""", unsafe_allow_html=True)

        st.markdown("""<div class="finding-box">
        <b>Finding 2:</b> Grade A P2P gives only <b>2.15% actual return</b> after defaults — FD gives 6.8%
        </div>""", unsafe_allow_html=True)

        st.markdown("""<div class="finding-box">
        <b>Finding 3:</b> XGBoost predicts default with <b>85.2% ROC-AUC</b>
        </div>""", unsafe_allow_html=True)

        st.markdown("""<div class="finding-box">
        <b>Finding 4:</b> Efficient Frontier gives <b>0% P2P</b> in optimal Indian HNI portfolio
        </div>""", unsafe_allow_html=True)

        st.markdown("""<div class="warning-box">
        ⚠️ <b>Important:</b> Indian P2P platforms claim 10–12% returns. This study shows actual realised returns are 2.15% (Grade A) after defaults — below Indian FD rates.
        </div>""", unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### 🚀 Get Started")
    st.info("👈 Use the left sidebar to navigate. Start with **📝 Risk Questionnaire** to get your personalised P2P allocation recommendation.")
