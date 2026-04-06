import streamlit as st
import plotly.graph_objects as go
import pandas as pd

def show():
    st.markdown("## 🇮🇳 India P2P Lending Context")
    st.markdown("*How LendingClub findings compare to Indian P2P platforms and RBI regulations*")
    st.markdown("---")

    # RBI Framework
    st.markdown("### 📋 RBI Regulatory Framework for NBFC-P2P (2017)")
    col1, col2, col3 = st.columns(3)
    col1.info("**Max per lender**\n\n₹50 Lakhs across all P2P platforms")
    col2.info("**Max loan tenure**\n\n36 months maximum")
    col3.info("**Escrow accounts**\n\nMandatory for all transactions")

    col4, col5, col6 = st.columns(3)
    col4.warning("**Guaranteed returns**\n\nStrictly PROHIBITED")
    col5.warning("**Registered platforms**\n\n19 NBFC-P2P as of 2024")
    col6.warning("**Min net owned fund**\n\n₹2 Crore required")

    st.markdown("---")

    # Platform comparison
    st.markdown("### 📊 LendingClub vs Indian Platforms")
    st.markdown("*Note: Indian platform returns are CLAIMED (gross of defaults). LendingClub returns are ACTUAL (net of defaults) from capstone research.*")

    comp_data = pd.DataFrame({
        'Metric': ['Claimed/Nominal Returns', 'Actual Returns (Net of Defaults)', 'Typical Default Rate',
                   'Avg Loan Ticket', 'Regulatory Framework', 'Data Transparency'],
        'LendingClub (US)': ['6–29% (by grade)', '2.15% (Grade A) to −3.88% (Grade G)',
                              '5–59% (by grade)', '$15,000', 'SEC regulated', 'Full loan-level data public'],
        'Faircent (India)': ['~12% claimed', 'Not disclosed', '~8–10% claimed', '₹50,000–₹2 lakhs',
                              'RBI NBFC-P2P', 'Aggregate stats only'],
        'LenDenClub (India)': ['~10–12% claimed', 'Not disclosed', '~7–9% claimed', '₹30,000–₹1 lakh',
                                'RBI NBFC-P2P', 'Aggregate stats only'],
    })

    st.dataframe(comp_data, use_container_width=True, hide_index=True)

    st.warning("""
    ⚠️ **Critical Research Insight:**
    Indian P2P platforms report **claimed gross returns of 10–12%**. LendingClub data shows that actual net returns (after defaults) for Grade A loans are only **2.15%** vs SBI FD of **6.8%**.
    If Indian platforms have similar default patterns (likely given similar borrower risk profiles), actual realised investor returns may be significantly below claimed figures and potentially below FD rates.
    This warrants investor caution and calls for RBI to mandate actual net return disclosures from NBFC-P2P platforms.
    """)

    st.markdown("---")

    # Why India is different
    st.markdown("### 🔍 Why Indian FD Rate Changes Everything")
    st.markdown("""
    The same LendingClub analysis in the **US context** vs **Indian context** produces very different conclusions:
    """)

    col_us, col_india = st.columns(2)
    with col_us:
        st.markdown("#### 🇺🇸 US Context")
        st.markdown("""
        - US Treasury rate: **~2–3%**
        - P2P Grade A return: **2.15%**
        - Sharpe vs Treasury: **~+0.04 (positive!)**
        - Conclusion: P2P Grade A **marginally beats** US risk-free rate

        → This is why US investors find P2P attractive
        """)

    with col_india:
        st.markdown("#### 🇮🇳 India Context")
        st.markdown("""
        - SBI FD rate: **6.8%**
        - P2P Grade A return: **2.15%**
        - Sharpe vs FD: **−1.155 (strongly negative)**
        - Conclusion: P2P Grade A **significantly underperforms** Indian FD

        → This is the original finding of this capstone study
        """)

    st.success("💡 **Key Contribution:** This study is the first to apply the Efficient Frontier and Sharpe Ratio framework to compare P2P returns specifically against Indian fixed-income benchmarks. This context-specific analysis changes the investment conclusion entirely.")

    st.markdown("---")

    # Regulatory comparison chart
    st.markdown("### 📈 P2P Market Size — India vs Global")
    fig = go.Figure(go.Bar(
        x=['USA\n(LendingClub peak)', 'UK\n(Zopa, Funding Circle)', 'China\n(pre-2019 crackdown)', 'India\n(current)'],
        y=[50000, 8000, 200000, 12000],
        marker_color=['#1F4E79','#2E86AB','#E74C3C','#FF9800'],
        text=['$50B cumulative', '£8B cumulative', '$200B (crashed)', '₹12,000 Cr cumulative'],
        textposition='outside'
    ))
    fig.update_layout(
        title='Cumulative P2P Lending Volume by Market (₹ Crore / USD Million equivalent)',
        yaxis_title='Volume (Crore ₹ / USD Mn)', height=380
    )
    st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")
    st.markdown("### 📌 Recommendations for Indian P2P Investors")

    recs = [
        ("🔴 Do NOT treat P2P as a fixed deposit alternative",
         "SBI FD gives 6.8% with zero risk. P2P Grade A gives only 2.15% after defaults. There is no yield advantage."),
        ("🟡 If you must invest in P2P: Grade A and B ONLY",
         "Grade C–G loans have default rates of 24–59% which completely wipe out interest income."),
        ("🟡 Maximum P2P allocation: 5–10% of fixed income",
         "Even the Efficient Frontier shows 0% is optimal. Any exposure is for diversification, not return."),
        ("🟢 Demand net return disclosure from platforms",
         "Platforms must disclose actual realised returns net of defaults, not just nominal rates."),
        ("🟢 Check platform NPA rates before investing",
         "RBI-registered platforms must disclose NPA data. Verify before committing capital."),
    ]
    for icon_title, detail in recs:
        st.markdown(f"""
        <div class="finding-box">
            <b>{icon_title}</b><br>
            <small>{detail}</small>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("""
    **Sources:**
    - Reserve Bank of India. (2017). *Master Directions — NBFC-P2P Platforms.* https://www.rbi.org.in
    - Faircent.com (2024). Investor returns page.
    - LenDenClub.com (2024). Investor portfolio performance.
    - Sangwan, V., Nayak, N. C., & Samanta, D. (2020). P2P lending in India: A regulatory perspective. *JFRC.*
    - Capstone Research: Kukde, M. (2024). *P2P Lending in Wealth Management.* Welingkar Institute.
    """)
