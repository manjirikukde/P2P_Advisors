import streamlit as st
import plotly.graph_objects as go

def show():
    st.markdown("## 📝 Investor Risk Profiling Questionnaire")
    st.markdown("""
    This questionnaire is designed based on **standard wealth management practice** (CFA Institute, 2022; SEBI Investor Charter, 2021).
    Answer all 10 questions honestly. Your responses will determine your risk profile and P2P allocation recommendation.
    """)
    st.markdown("---")

    scores = {}

    # ── Q1: Investment Horizon ────────────────────────────────────────────────
    st.markdown("### 📅 Section A: Investment Horizon & Goals")
    st.markdown('<div class="section-header">Question 1: What is your primary investment horizon for this portfolio?</div>', unsafe_allow_html=True)
    q1 = st.radio("Select one:", [
        "Less than 1 year — I need the money soon",
        "1 to 3 years — Medium-term goal (education, car, renovation)",
        "3 to 7 years — Long-term goal (retirement, child's marriage)",
        "More than 7 years — Very long-term wealth creation"
    ], key="q1", index=1)
    scores['q1'] = {"Less than 1 year — I need the money soon": 0,
                    "1 to 3 years — Medium-term goal (education, car, renovation)": 3,
                    "3 to 7 years — Long-term goal (retirement, child's marriage)": 7,
                    "More than 7 years — Very long-term wealth creation": 10}[q1]

    st.markdown("---")

    # ── Q2: Income Stability ──────────────────────────────────────────────────
    st.markdown('<div class="section-header">Question 2: How would you describe your current income stability?</div>', unsafe_allow_html=True)
    q2 = st.radio("Select one:", [
        "Retired or on fixed pension — income is fixed and cannot increase",
        "Salaried employee — stable income, unlikely to grow significantly",
        "Business owner — income varies but generally predictable",
        "Entrepreneur / investor — income is variable but with high upside potential"
    ], key="q2", index=1)
    scores['q2'] = {"Retired or on fixed pension — income is fixed and cannot increase": 0,
                    "Salaried employee — stable income, unlikely to grow significantly": 4,
                    "Business owner — income varies but generally predictable": 7,
                    "Entrepreneur / investor — income is variable but with high upside potential": 10}[q2]

    st.markdown("---")
    st.markdown("### 📉 Section B: Loss Tolerance")

    # ── Q3: Loss Reaction ─────────────────────────────────────────────────────
    st.markdown('<div class="section-header">Question 3: If your ₹10 lakh investment dropped to ₹8 lakhs in one year, what would you do?</div>', unsafe_allow_html=True)
    q3 = st.radio("Select one:", [
        "I would immediately exit and move everything to FD — I cannot tolerate any loss",
        "I would be very worried and reduce my risky investments",
        "I would be uncomfortable but would wait for recovery",
        "I would stay calm — short-term drops are normal in investing",
        "I would see it as a buying opportunity and invest more"
    ], key="q3", index=1)
    scores['q3'] = {
        "I would immediately exit and move everything to FD — I cannot tolerate any loss": 0,
        "I would be very worried and reduce my risky investments": 2,
        "I would be uncomfortable but would wait for recovery": 5,
        "I would stay calm — short-term drops are normal in investing": 8,
        "I would see it as a buying opportunity and invest more": 10
    }[q3]

    st.markdown("---")

    # ── Q4: Maximum Acceptable Loss ───────────────────────────────────────────
    st.markdown('<div class="section-header">Question 4: What is the MAXIMUM loss you can afford in any single year without affecting your lifestyle?</div>', unsafe_allow_html=True)
    q4 = st.radio("Select one:", [
        "Zero — I cannot afford any loss",
        "Up to 5% (₹50,000 on ₹10 lakh)",
        "Up to 10% (₹1 lakh on ₹10 lakh)",
        "Up to 20% (₹2 lakhs on ₹10 lakh)",
        "More than 20% — I have other income sources to cover this"
    ], key="q4", index=1)
    scores['q4'] = {
        "Zero — I cannot afford any loss": 0,
        "Up to 5% (₹50,000 on ₹10 lakh)": 2,
        "Up to 10% (₹1 lakh on ₹10 lakh)": 5,
        "Up to 20% (₹2 lakhs on ₹10 lakh)": 8,
        "More than 20% — I have other income sources to cover this": 10
    }[q4]

    st.markdown("---")
    st.markdown("### 💰 Section C: Financial Situation")

    # ── Q5: Emergency Fund ────────────────────────────────────────────────────
    st.markdown('<div class="section-header">Question 5: Do you have a separate emergency fund covering at least 6 months of expenses?</div>', unsafe_allow_html=True)
    q5 = st.radio("Select one:", [
        "No — this investment IS my emergency fund",
        "No — I have some savings but not 6 months",
        "Yes — I have 6 months of expenses saved separately",
        "Yes — I have more than 12 months of expenses saved separately"
    ], key="q5", index=1)
    scores['q5'] = {
        "No — this investment IS my emergency fund": 0,
        "No — I have some savings but not 6 months": 3,
        "Yes — I have 6 months of expenses saved separately": 7,
        "Yes — I have more than 12 months of expenses saved separately": 10
    }[q5]

    st.markdown("---")

    # ── Q6: Debt Situation ────────────────────────────────────────────────────
    st.markdown('<div class="section-header">Question 6: What is your current debt situation?</div>', unsafe_allow_html=True)
    q6 = st.radio("Select one:", [
        "Heavy debt — EMIs take more than 50% of my monthly income",
        "Moderate debt — EMIs take 25–50% of monthly income",
        "Light debt — EMIs take less than 25% of monthly income (home loan only)",
        "Debt-free — no outstanding loans or EMIs"
    ], key="q6", index=1)
    scores['q6'] = {
        "Heavy debt — EMIs take more than 50% of my monthly income": 0,
        "Moderate debt — EMIs take 25–50% of monthly income": 3,
        "Light debt — EMIs take less than 25% of monthly income (home loan only)": 7,
        "Debt-free — no outstanding loans or EMIs": 10
    }[q6]

    st.markdown("---")
    st.markdown("### 📚 Section D: Investment Knowledge & Experience")

    # ── Q7: Investment Knowledge ──────────────────────────────────────────────
    st.markdown('<div class="section-header">Question 7: How would you rate your knowledge of financial instruments?</div>', unsafe_allow_html=True)
    q7 = st.radio("Select one:", [
        "Basic — I know about FD and savings accounts only",
        "Intermediate — I understand mutual funds and insurance",
        "Good — I understand stocks, bonds, and risk-return tradeoffs",
        "Advanced — I understand Sharpe Ratio, portfolio theory, and alternative investments"
    ], key="q7", index=1)
    scores['q7'] = {
        "Basic — I know about FD and savings accounts only": 2,
        "Intermediate — I understand mutual funds and insurance": 5,
        "Good — I understand stocks, bonds, and risk-return tradeoffs": 8,
        "Advanced — I understand Sharpe Ratio, portfolio theory, and alternative investments": 10
    }[q7]

    st.markdown("---")

    # ── Q8: Prior Investment Experience ───────────────────────────────────────
    st.markdown('<div class="section-header">Question 8: Which of these investments do you currently hold or have held before?</div>', unsafe_allow_html=True)
    q8 = st.radio("Select one:", [
        "Only FD and savings — no market-linked instruments",
        "FD + PPF + insurance + maybe 1-2 mutual funds",
        "FD + Mutual Funds + some direct stocks",
        "FD + MF + Stocks + Bonds + possibly alternative investments"
    ], key="q8", index=1)
    scores['q8'] = {
        "Only FD and savings — no market-linked instruments": 2,
        "FD + PPF + insurance + maybe 1-2 mutual funds": 4,
        "FD + Mutual Funds + some direct stocks": 7,
        "FD + MF + Stocks + Bonds + possibly alternative investments": 10
    }[q8]

    st.markdown("---")
    st.markdown("### 🎯 Section E: P2P Specific")

    # ── Q9: P2P Knowledge ─────────────────────────────────────────────────────
    st.markdown('<div class="section-header">Question 9: How familiar are you with P2P lending as an investment?</div>', unsafe_allow_html=True)
    q9 = st.radio("Select one:", [
        "I have never heard of P2P lending",
        "I have heard of it but never invested",
        "I have researched it and understand the risks",
        "I have already invested in P2P platforms (Faircent, LenDenClub, etc.)"
    ], key="q9", index=1)
    scores['q9'] = {
        "I have never heard of P2P lending": 0,
        "I have heard of it but never invested": 3,
        "I have researched it and understand the risks": 7,
        "I have already invested in P2P platforms (Faircent, LenDenClub, etc.)": 10
    }[q9]

    st.markdown("---")

    # ── Q10: Return vs Safety ─────────────────────────────────────────────────
    st.markdown('<div class="section-header">Question 10: What is your PRIMARY goal for this fixed-income portfolio?</div>', unsafe_allow_html=True)
    q10 = st.radio("Select one:", [
        "Capital protection — I do NOT want to lose even a single rupee",
        "Stable income — regular returns just above FD rate",
        "Balanced growth — beat FD by 1–2% accepting some risk",
        "Maximum returns — I want the highest possible return even if it means higher risk"
    ], key="q10", index=1)
    scores['q10'] = {
        "Capital protection — I do NOT want to lose even a single rupee": 0,
        "Stable income — regular returns just above FD rate": 3,
        "Balanced growth — beat FD by 1–2% accepting some risk": 7,
        "Maximum returns — I want the highest possible return even if it means higher risk": 10
    }[q10]

    st.markdown("---")

    # ── SUBMIT BUTTON ─────────────────────────────────────────────────────────
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        submitted = st.button("🎯 Calculate My Risk Profile", type="primary", use_container_width=True)

    if submitted:
        total_score = sum(scores.values())
        max_score = 100

        # Determine risk profile
        if total_score <= 35:
            profile = "Conservative"
            badge_class = "risk-badge-conservative"
            p2p_min, p2p_max = 0, 8
            p2p_rec = 5
            fd_pct = 55
            bond_pct = 25
            mf_pct = 10
            color = "#28a745"
            emoji = "🟢"
            description = "You prioritise capital protection above returns. Your portfolio should be heavily weighted towards Fixed Deposits and Government Bonds, with minimal or zero P2P exposure."
        elif total_score <= 65:
            profile = "Moderate"
            badge_class = "risk-badge-moderate"
            p2p_min, p2p_max = 8, 18
            p2p_rec = 12
            fd_pct = 40
            bond_pct = 25
            mf_pct = 23
            color = "#ffc107"
            emoji = "🟡"
            description = "You seek a balance between safety and returns. A small P2P allocation (Grade A/B only) adds diversification while FD and Debt MF remain the core holdings."
        else:
            profile = "Aggressive"
            badge_class = "risk-badge-aggressive"
            p2p_min, p2p_max = 18, 27
            p2p_rec = 22
            fd_pct = 25
            bond_pct = 20
            mf_pct = 33
            color = "#dc3545"
            emoji = "🔴"
            description = "You are return-seeking and can tolerate higher risk. A larger P2P allocation is possible, but ONLY in Grade A and B loans. Note that even at 27% P2P, the Efficient Frontier analysis shows a reduced Sharpe Ratio vs the pure FD+MF optimal portfolio."

        # Store in session state
        st.session_state['risk_profile'] = profile
        st.session_state['risk_score'] = total_score
        st.session_state['p2p_rec'] = p2p_rec
        st.session_state['fd_pct'] = fd_pct
        st.session_state['bond_pct'] = bond_pct
        st.session_state['mf_pct'] = mf_pct

        st.markdown("---")
        st.markdown("## 🎉 Your Risk Profile Result")

        # Score gauge
        col_gauge, col_result = st.columns([1, 1.2])
        with col_gauge:
            fig = go.Figure(go.Indicator(
                mode="gauge+number",
                value=total_score,
                domain={'x': [0, 1], 'y': [0, 1]},
                title={'text': "Risk Score", 'font': {'size': 18}},
                gauge={
                    'axis': {'range': [0, 100], 'tickwidth': 1},
                    'bar': {'color': color},
                    'steps': [
                        {'range': [0, 35], 'color': '#d4edda'},
                        {'range': [35, 65], 'color': '#fff3cd'},
                        {'range': [65, 100], 'color': '#f8d7da'}
                    ],
                    'threshold': {'line': {'color': "black", 'width': 3}, 'thickness': 0.75, 'value': total_score}
                }
            ))
            fig.update_layout(height=300, margin=dict(l=20, r=20, t=40, b=20))
            st.plotly_chart(fig, use_container_width=True)

        with col_result:
            st.markdown(f"### {emoji} Risk Profile: **{profile}**")
            st.markdown(f"**Score: {total_score} / 100**")
            st.markdown(f"""
| Score Range | Profile |
|---|---|
| 0 – 35 | 🟢 Conservative |
| 36 – 65 | 🟡 Moderate |
| 66 – 100 | 🔴 Aggressive |

**Your score: {total_score}** → **{profile}**
            """)
            st.info(description)

        st.markdown("---")
        st.markdown("## 💼 Your Recommended Portfolio Allocation")

        # Portfolio pie
        col_pie, col_details = st.columns([1, 1])
        with col_pie:
            remaining = 100 - p2p_rec - fd_pct - bond_pct - mf_pct
            labels = ['SBI FD (3yr)', 'Debt MF (Corp Bond)', 'Govt Bond (10yr)', f'P2P Grade A/B ({p2p_rec}%)', 'Debt MF (Gilt)']
            values = [fd_pct, mf_pct, bond_pct, p2p_rec, max(0, remaining)]
            colors_pie = ['#1F4E79', '#2E86AB', '#28a745', '#E74C3C', '#6c757d']

            fig2 = go.Figure(go.Pie(
                labels=labels, values=values,
                hole=0.4,
                marker=dict(colors=colors_pie, line=dict(color='white', width=2)),
                textinfo='label+percent',
                textfont_size=11
            ))
            fig2.update_layout(
                title=f"Recommended Portfolio — {profile} HNI",
                height=380,
                legend=dict(orientation='h', yanchor='bottom', y=-0.3),
                margin=dict(t=50, b=80)
            )
            st.plotly_chart(fig2, use_container_width=True)

        with col_details:
            st.markdown("### 📋 Allocation Details")
            st.markdown(f"""
| Asset | Allocation | Why |
|---|---|---|
| SBI FD (3yr) | **{fd_pct}%** | Safe, guaranteed 6.9% |
| Govt Bond (10yr) | **{bond_pct}%** | Slightly higher yield, low risk |
| Debt MF (Corp Bond) | **{mf_pct}%** | Best Sharpe (0.35) among all assets |
| P2P Grade A/B | **{p2p_rec}%** | {"Small diversification exposure — Grade A/B only" if p2p_rec > 0 else "NOT recommended — FD dominates on risk-adjusted basis"} |
            """)

            # Expected portfolio metrics
            exp_return = (fd_pct*0.069 + bond_pct*0.071 + mf_pct*0.075 + p2p_rec*0.0215) / 100
            exp_risk = (fd_pct*0.003 + bond_pct*0.018 + mf_pct*0.020 + p2p_rec*0.0403) / 100
            sharpe = (exp_return - 0.068) / max(exp_risk, 0.001)

            st.markdown("### 📈 Expected Portfolio Metrics")
            m1, m2, m3 = st.columns(3)
            m1.metric("Expected Return", f"{exp_return*100:.2f}%")
            m2.metric("Risk (Std Dev)", f"{exp_risk*100:.2f}%")
            m3.metric("Sharpe Ratio", f"{sharpe:.3f}")

            if p2p_rec > 0:
                st.warning(f"""
⚠️ **Research Finding:** The Efficient Frontier analysis gives **0% P2P** in the mathematically optimal portfolio.
The {p2p_rec}% P2P allocation shown here is for diversification purposes only, at your request as a {profile.lower()} investor.
**Always restrict P2P to Grade A or B loans only.**
                """)
            else:
                st.success("""
✅ **Optimal Portfolio:** Your conservative profile aligns with the research finding that the Efficient Frontier optimal portfolio has 0% P2P allocation. FD + Debt MF + Govt Bonds is the best combination for your risk appetite.
                """)

        st.markdown("---")
        st.success("✅ Your risk profile has been saved! Navigate to **💼 Portfolio Recommendation** for detailed analysis or **🔍 Loan Screener** to evaluate specific P2P loans.")
