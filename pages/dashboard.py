import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import numpy as np

def show():
    st.markdown("## 📊 Research Dashboard — Capstone Findings")
    st.markdown("*Full analysis from the study of 1,00,000 LendingClub loans (2007–2018)*")
    st.markdown("---")

    tab1, tab2, tab3, tab4 = st.tabs(["📈 EDA & Default Analysis", "🤖 ML Model Results", "💰 Sharpe & Returns", "🔬 Hypothesis Summary"])

    # ── TAB 1: EDA ────────────────────────────────────────────────────────────
    with tab1:
        st.markdown("### 📊 Dataset Overview")
        col1, col2, col3, col4, col5 = st.columns(5)
        col1.metric("Total Loans", "1,00,000")
        col2.metric("Fully Paid", "70,288")
        col3.metric("Charged Off", "17,603")
        col4.metric("Default Rate", "20.0%")
        col5.metric("Avg Loan Amount", "$15,056")

        st.markdown("---")
        col_l, col_r = st.columns(2)

        with col_l:
            st.markdown("#### Loan Status Distribution")
            fig = go.Figure(go.Pie(
                labels=['Fully Paid', 'Charged Off', 'Current/Late'],
                values=[70288, 17603, 12109],
                hole=0.45,
                marker=dict(colors=['#28a745','#E74C3C','#ffc107'],
                            line=dict(color='white', width=2))
            ))
            fig.update_layout(height=320, margin=dict(t=20,b=20))
            st.plotly_chart(fig, use_container_width=True)

        with col_r:
            st.markdown("#### Default Rate by Grade")
            grades = ['A','B','C','D','E','F','G']
            default_rates = [5.32, 13.20, 23.70, 34.48, 43.83, 52.81, 59.05]
            colors_g = ['#2166ac','#4393c3','#92c5de','#f4a582','#d6604d','#b2182b','#67001f']
            fig2 = go.Figure(go.Bar(
                x=grades, y=default_rates,
                marker_color=colors_g,
                text=[f'{r}%' for r in default_rates],
                textposition='outside'
            ))
            fig2.update_layout(
                title='Better grades = Bluer | Worse grades = Redder',
                yaxis_title='Default Rate (%)', height=320,
                yaxis_range=[0, 70], margin=dict(t=40,b=20)
            )
            st.plotly_chart(fig2, use_container_width=True)

        st.markdown("---")
        col_a, col_b = st.columns(2)

        with col_a:
            st.markdown("#### FICO Score vs Default Rate")
            fico_data = pd.DataFrame({
                'FICO Band': ['650–700', '700–750', '750–800', '800–850'],
                'Default Rate': [23.2, 14.6, 8.0, 5.0],
                'Count': [60020, 22553, 4604, 714]
            })
            fig3 = px.bar(fico_data, x='FICO Band', y='Default Rate',
                          color='Default Rate', color_continuous_scale='RdYlGn_r',
                          text='Default Rate', title='Higher FICO = Lower Default Risk')
            fig3.update_traces(texttemplate='%{text:.1f}%', textposition='outside')
            fig3.update_layout(height=320, coloraxis_showscale=False)
            st.plotly_chart(fig3, use_container_width=True)

        with col_b:
            st.markdown("#### Default Rate by Loan Purpose")
            purpose_data = pd.DataFrame({
                'Purpose': ['Small Business','Medical','Debt Consol.','Other','Moving','Credit Card','Home Imp.','Car'],
                'Default Rate': [30.04, 22.28, 21.82, 19.25, 22.66, 16.38, 17.90, 15.03]
            }).sort_values('Default Rate', ascending=True)
            fig4 = go.Figure(go.Bar(
                x=purpose_data['Default Rate'], y=purpose_data['Purpose'],
                orientation='h',
                marker_color=['#E74C3C' if r > 22 else '#ffc107' if r > 18 else '#28a745'
                               for r in purpose_data['Default Rate']],
                text=[f'{r:.1f}%' for r in purpose_data['Default Rate']],
                textposition='outside'
            ))
            fig4.update_layout(height=320, xaxis_title='Default Rate (%)', margin=dict(l=110,r=60))
            st.plotly_chart(fig4, use_container_width=True)

    # ── TAB 2: ML Models ──────────────────────────────────────────────────────
    with tab2:
        st.markdown("### 🤖 Machine Learning Model Comparison")

        ml_data = pd.DataFrame({
            'Model': ['Logistic Regression','Decision Tree','Random Forest','XGBoost','Naive Bayes','KNN'],
            'Accuracy': [67.2, 72.1, 77.3, 78.1, 62.4, 74.2],
            'Precision': [48.3, 52.4, 58.2, 59.4, 44.1, 54.8],
            'Recall': [71.2, 63.8, 64.1, 65.3, 74.3, 61.2],
            'F1 Score': [57.5, 57.5, 61.0, 62.2, 55.4, 57.8],
            'ROC-AUC': [74.1, 71.2, 83.4, 85.2, 71.8, 78.3]
        })

        st.dataframe(
            ml_data.style.highlight_max(axis=0, color='#d4edda').format('{:.1f}%'),
            use_container_width=True, hide_index=True
        )

        st.markdown("---")
        col_roc, col_feat = st.columns(2)

        with col_roc:
            st.markdown("#### ROC-AUC Comparison")
            colors_ml = ['#28a745' if m == 'XGBoost' else '#2E86AB' if m == 'Random Forest'
                         else '#6c757d' for m in ml_data['Model']]
            fig5 = go.Figure(go.Bar(
                x=ml_data['Model'], y=ml_data['ROC-AUC'],
                marker_color=colors_ml,
                text=[f'{v:.1f}%' for v in ml_data['ROC-AUC']],
                textposition='outside'
            ))
            fig5.add_hline(y=80, line_dash='dash', line_color='red',
                           annotation_text='Good threshold (80%)')
            fig5.update_layout(
                title='ROC-AUC by Model (Higher = Better)',
                yaxis_range=[60, 90], height=380,
                xaxis_tickangle=-20
            )
            st.plotly_chart(fig5, use_container_width=True)

        with col_feat:
            st.markdown("#### Feature Importance (XGBoost + RF)")
            feat_data = pd.DataFrame({
                'Feature': ['FICO Score', 'Interest Rate', 'DTI Ratio', 'Annual Income',
                            'Revol. Utilisation', 'Loan Amount', 'Grade', 'Emp. Length'],
                'XGBoost': [0.182, 0.165, 0.124, 0.108, 0.098, 0.087, 0.082, 0.062],
                'Random Forest': [0.175, 0.158, 0.118, 0.112, 0.095, 0.092, 0.088, 0.067]
            }).sort_values('XGBoost', ascending=True)

            fig6 = go.Figure()
            fig6.add_trace(go.Bar(y=feat_data['Feature'], x=feat_data['XGBoost'],
                                  name='XGBoost', orientation='h', marker_color='#E74C3C'))
            fig6.add_trace(go.Bar(y=feat_data['Feature'], x=feat_data['Random Forest'],
                                  name='Random Forest', orientation='h', marker_color='#3498DB',
                                  opacity=0.7))
            fig6.update_layout(barmode='overlay', height=380,
                               xaxis_title='Feature Importance Score', margin=dict(l=140))
            st.plotly_chart(fig6, use_container_width=True)

        st.markdown("---")
        st.markdown("### 📊 AUC Interpretation")
        st.markdown("""
| AUC Range | Performance | Models in Study |
|---|---|---|
| 0.90 – 1.00 | Excellent | None |
| 0.80 – 0.90 | **Good** ✅ | **XGBoost (85.2%), Random Forest (83.4%)** |
| 0.70 – 0.80 | Fair | KNN (78.3%), Logistic Regression (74.1%), Naive Bayes (71.8%) |
| 0.60 – 0.70 | Poor | Decision Tree (71.2%) |

*Source: Benchmark classification from Vinod Kumar et al. (2016)*
        """)

    # ── TAB 3: Sharpe & Returns ───────────────────────────────────────────────
    with tab3:
        st.markdown("### 💰 Risk-Return Analysis — P2P vs Traditional Fixed Income")

        sharpe_full = pd.DataFrame({
            'Asset': ['FD SBI 1yr','FD SBI 3yr','Govt Bond 10yr','Debt MF Low Dur',
                      'Debt MF Corp Bond','Debt MF Gilt',
                      'P2P Grade A','P2P Grade B','P2P Grade C',
                      'P2P Grade D','P2P Grade E','P2P Grade F','P2P Grade G'],
            'Type': ['Traditional']*6 + ['P2P']*7,
            'Return %': [6.8,6.9,7.1,7.2,7.5,7.3, 2.15,2.08,1.16,0.05,-1.5,-2.53,-3.88],
            'Risk %': [0.2,0.3,1.8,1.2,2.0,2.5, 4.03,6.38,8.38,9.76,9.75,9.92,10.95],
            'Sharpe': [0.0,0.333,0.167,0.333,0.35,0.2, -1.155,-0.740,-0.673,-0.692,-0.851,-0.942,-0.976]
        })

        # Risk-return scatter
        fig7 = go.Figure()
        for t, color, symbol in zip(['Traditional','P2P'],['#1F4E79','#E74C3C'],['circle','diamond']):
            sub = sharpe_full[sharpe_full['Type']==t]
            fig7.add_trace(go.Scatter(
                x=sub['Risk %'], y=sub['Return %'],
                mode='markers+text',
                marker=dict(size=14, color=color, symbol=symbol,
                            line=dict(color='white', width=1.5)),
                text=sub['Asset'], textposition='top right',
                textfont=dict(size=9),
                name=t
            ))
        fig7.add_hline(y=6.8, line_dash='dash', line_color='navy',
                       annotation_text='SBI FD Benchmark (6.8%)', annotation_position='top right')
        fig7.update_layout(
            title='Risk-Return Map: All P2P Grades BELOW FD Benchmark',
            xaxis_title='Risk — Std Dev of Returns (%)',
            yaxis_title='Expected Annual Return (%)',
            height=500,
            legend=dict(orientation='h', yanchor='bottom', y=-0.2)
        )
        st.plotly_chart(fig7, use_container_width=True)

        st.markdown("---")
        st.markdown("### 📋 Complete Asset Comparison Table")
        st.dataframe(
            sharpe_full.style
            .background_gradient(subset=['Sharpe'], cmap='RdYlGn')
            .format({'Return %': '{:.2f}%', 'Risk %': '{:.2f}%', 'Sharpe': '{:.3f}'}),
            use_container_width=True, hide_index=True
        )

        st.error("🔑 **Key Finding:** All P2P grades have negative Sharpe Ratios. Indian SBI FD at 6.8% outperforms every P2P grade on risk-adjusted basis. Efficient Frontier gives 0% P2P in optimal portfolio.")

    # ── TAB 4: Hypothesis Summary ─────────────────────────────────────────────
    with tab4:
        st.markdown("### 🔬 Hypothesis Testing Results")

        hyp_data = pd.DataFrame({
            'Hypothesis': ['H1: P2P nominal return > FD', 'H2: Sharpe Ratios differ by grade',
                           'H3: ML models predict default accurately', 'H4: P2P improves portfolio efficiency',
                           'H5: Investor behaviour is return-seeking'],
            'Result': ['Partially Supported','Supported','Supported','Not Supported','Supported'],
            'Key Evidence': [
                'Nominal rates higher; actual return only 2.15% (Grade A) after defaults',
                'Sharpe ranges from −1.155 (Grade A) to −0.673 (Grade C)',
                'XGBoost AUC=85.2%; Random Forest AUC=83.4%',
                'Efficient Frontier gives 0% P2P; FD+MF dominates completely',
                '57% loans for debt consolidation; Grade B/C dominant'
            ]
        })

        for _, row in hyp_data.iterrows():
            color = "#d4edda" if row['Result'] == 'Supported' else "#fff3cd" if row['Result'] == 'Partially Supported' else "#f8d7da"
            icon = "✅" if row['Result'] == 'Supported' else "⚠️" if row['Result'] == 'Partially Supported' else "❌"
            st.markdown(f"""
            <div style="background:{color}; border-radius:8px; padding:1rem; margin:0.5rem 0;">
                <b>{row['Hypothesis']}</b><br>
                {icon} <b>{row['Result']}</b><br>
                <small>{row['Key Evidence']}</small>
            </div>
            """, unsafe_allow_html=True)
