import streamlit as st
import plotly.graph_objects as go
import numpy as np

def predict_default(grade, int_rate, dti, fico, annual_inc, emp_years, revol_util, purpose_risk):
    """
    Rule-based default probability estimator calibrated from capstone research findings.
    Calibrated using LendingClub actual default rates from 1,00,000 loan dataset.
    """
    grade_base = {'A': 0.0532, 'B': 0.132, 'C': 0.237, 'D': 0.3448, 'E': 0.4383, 'F': 0.5281, 'G': 0.5905}
    base = grade_base[grade]

    # Adjustments from feature importance analysis
    fico_adj = -0.002 * (fico - 700)           # Higher FICO = lower default
    dti_adj = 0.003 * max(0, dti - 15)         # Higher DTI = higher default
    rate_adj = 0.008 * max(0, int_rate - 12)   # Higher rate = higher default
    inc_adj = -0.00001 * min(annual_inc, 200000) # Higher income = lower default
    emp_adj = -0.005 * min(emp_years, 10)       # More experience = lower default
    util_adj = 0.001 * max(0, revol_util - 50)  # High utilisation = higher default
    purpose_adj = purpose_risk * 0.05           # Purpose risk factor

    prob = base + fico_adj + dti_adj + rate_adj + inc_adj + emp_adj + util_adj + purpose_adj
    return min(max(prob, 0.01), 0.99)

def get_feature_contributions(grade, int_rate, dti, fico, annual_inc, emp_years, revol_util, purpose_risk):
    grade_base = {'A': 0.0532, 'B': 0.132, 'C': 0.237, 'D': 0.3448, 'E': 0.4383, 'F': 0.5281, 'G': 0.5905}
    return {
        'Grade': grade_base[grade],
        'FICO Score': round(-0.002 * (fico - 700), 4),
        'Interest Rate': round(0.008 * max(0, int_rate - 12), 4),
        'DTI Ratio': round(0.003 * max(0, dti - 15), 4),
        'Annual Income': round(-0.00001 * min(annual_inc, 200000), 4),
        'Employment Length': round(-0.005 * min(emp_years, 10), 4),
        'Revolving Utilisation': round(0.001 * max(0, revol_util - 50), 4),
        'Loan Purpose': round(purpose_risk * 0.05, 4),
    }

def show():
    st.markdown("## 🔍 P2P Loan Screener")
    st.markdown("""
    Enter the details of a specific P2P loan to get a **default probability estimate** and **investment recommendation**.
    This tool is calibrated from the capstone study's analysis of 1,00,000 LendingClub loans using XGBoost (ROC-AUC: 85.2%).
    """)
    st.markdown("---")

    col_form, col_result = st.columns([1, 1.2])

    with col_form:
        st.markdown("### 📋 Enter Loan Details")

        grade = st.selectbox("Loan Grade", ['A', 'B', 'C', 'D', 'E', 'F', 'G'],
                             help="A = safest (5.3% default), G = riskiest (59.1% default)")

        int_rate = st.slider("Interest Rate (%)", 5.0, 30.0, 12.0, 0.1,
                             help="Higher rates = higher risk borrowers")

        fico = st.slider("FICO Credit Score", 600, 850, 700, 5,
                         help="Higher FICO = lower default probability")

        dti = st.slider("Debt-to-Income Ratio (DTI %)", 0.0, 50.0, 18.0, 0.5,
                        help="Higher DTI = borrower is more indebted = higher risk")

        annual_inc = st.number_input("Borrower Annual Income ($)", 10000, 500000, 65000, 1000,
                                     help="Higher income = lower default risk")

        emp_years = st.slider("Employment Length (years)", 0, 10, 5,
                              help="Longer employment = more stable borrower")

        revol_util = st.slider("Revolving Credit Utilisation (%)", 0.0, 100.0, 45.0, 1.0,
                               help="How much of available credit is being used. High = risky")

        purpose = st.selectbox("Loan Purpose", [
            "debt_consolidation", "credit_card", "home_improvement",
            "car", "medical", "small_business", "vacation", "moving", "other"
        ])
        purpose_risk_map = {
            "credit_card": -0.2, "car": -0.3, "home_improvement": -0.1,
            "debt_consolidation": 0.1, "medical": 0.2, "vacation": 0.1,
            "moving": 0.2, "small_business": 0.5, "other": 0.15
        }
        purpose_risk = purpose_risk_map[purpose]

        st.markdown("---")
        analyse = st.button("🔍 Analyse This Loan", type="primary", use_container_width=True)

    with col_result:
        if analyse:
            prob = predict_default(grade, int_rate, dti, fico, annual_inc, emp_years, revol_util, purpose_risk)
            contributions = get_feature_contributions(grade, int_rate, dti, fico, annual_inc, emp_years, revol_util, purpose_risk)

            # Decision
            if prob < 0.15:
                decision = "✅ CONSIDER INVESTING"
                dec_color = "#28a745"
                dec_bg = "#d4edda"
                advice = "Low default probability. Grade A/B loan with strong borrower profile. Suitable for conservative and moderate HNI portfolios."
            elif prob < 0.30:
                decision = "⚠️ INVEST WITH CAUTION"
                dec_color = "#856404"
                dec_bg = "#fff3cd"
                advice = "Moderate default probability. Suitable only for aggressive HNI portfolios with limited exposure. Ensure loan amount is < 0.5% of total portfolio."
            else:
                decision = "❌ AVOID THIS LOAN"
                dec_color = "#721c24"
                dec_bg = "#f8d7da"
                advice = "High default probability. Based on capstone research findings, Grade C–G loans with high DTI or low FICO deliver negative actual returns after defaults. Do NOT recommend to HNI clients."

            # Gauge
            fig = go.Figure(go.Indicator(
                mode="gauge+number",
                value=prob * 100,
                number={'suffix': '%', 'font': {'size': 36}},
                title={'text': "Default Probability", 'font': {'size': 16}},
                gauge={
                    'axis': {'range': [0, 100]},
                    'bar': {'color': '#E74C3C' if prob > 0.3 else '#ffc107' if prob > 0.15 else '#28a745'},
                    'steps': [
                        {'range': [0, 15], 'color': '#d4edda'},
                        {'range': [15, 30], 'color': '#fff3cd'},
                        {'range': [30, 100], 'color': '#f8d7da'}
                    ]
                }
            ))
            fig.update_layout(height=280, margin=dict(l=20, r=20, t=50, b=20))
            st.plotly_chart(fig, use_container_width=True)

            st.markdown(f"""
            <div style="background:{dec_bg}; border: 2px solid {dec_color}; border-radius:8px; padding:1rem; text-align:center;">
                <h3 style="color:{dec_color}; margin:0;">{decision}</h3>
                <p style="margin:0.5rem 0 0 0; color:{dec_color};">{advice}</p>
            </div>
            """, unsafe_allow_html=True)

            st.markdown("---")
            st.markdown("### 🔎 Feature Impact Analysis (SHAP-style)")
            st.markdown("*Which factors are driving this prediction?*")

            feat_df_items = [(k, v) for k, v in contributions.items() if k != 'Grade']
            feat_names = [f[0] for f in feat_df_items]
            feat_vals = [f[1] for f in feat_df_items]
            feat_colors = ['#E74C3C' if v > 0 else '#28a745' for v in feat_vals]

            fig2 = go.Figure(go.Bar(
                x=feat_vals, y=feat_names, orientation='h',
                marker_color=feat_colors,
                text=[f'+{v:.3f}' if v > 0 else f'{v:.3f}' for v in feat_vals],
                textposition='outside'
            ))
            fig2.add_vline(x=0, line_color='black', line_width=1)
            fig2.update_layout(
                title=f'Feature Impact — Grade {grade} Base: {contributions["Grade"]:.1%}',
                xaxis_title='Impact on Default Probability (Red = increases risk, Green = decreases)',
                height=320,
                margin=dict(l=150, r=80)
            )
            st.plotly_chart(fig2, use_container_width=True)

            # Expected return
            st.markdown("### 💰 Expected Return Calculation")
            grade_returns = {'A':2.15,'B':2.08,'C':1.16,'D':0.05,'E':-1.50,'F':-2.53,'G':-3.88}
            exp_ret = grade_returns[grade]
            m1, m2, m3 = st.columns(3)
            m1.metric("Grade Avg Return", f"{exp_ret:.2f}%", help="Actual realised return from capstone dataset")
            m2.metric("FD Return (Benchmark)", "6.80%")
            m3.metric("Return vs FD", f"{exp_ret - 6.80:.2f}%",
                      delta=f"{exp_ret - 6.80:.2f}%",
                      delta_color="inverse" if exp_ret < 6.80 else "normal")

            if exp_ret < 6.80:
                st.error(f"⚠️ This Grade {grade} loan delivers **{exp_ret:.2f}%** actual return vs FD **6.80%**. An Indian FD is a strictly better investment on risk-adjusted basis.")
        else:
            st.markdown("### 📊 Grade-wise Default Rate Reference")
            st.markdown("""
| Grade | Default Rate | Avg Interest | Actual Return | Recommendation |
|---|---|---|---|---|
| A | 5.32% | 6.80% | 2.15% | ⚠️ Below FD rate |
| B | 13.20% | 9.97% | 2.08% | ⚠️ Below FD rate |
| C | 23.70% | 13.13% | 1.16% | ❌ Avoid |
| D | 34.48% | 16.71% | 0.05% | ❌ Avoid |
| E | 43.83% | 19.11% | −1.50% | ❌ Losing money |
| F | 52.81% | 23.44% | −2.53% | ❌ Losing money |
| G | 59.05% | 27.52% | −3.88% | ❌ Losing money |

*Source: Capstone study analysis of 1,00,000 LendingClub loans (2007–2018)*
            """)
            st.info("👈 Fill in the loan details on the left and click **Analyse This Loan** to get your recommendation.")
