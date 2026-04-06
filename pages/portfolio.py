import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import numpy as np
import pandas as pd

def show():
    st.markdown("## 💼 Portfolio Recommendation")

    # Check if questionnaire was completed
    if 'risk_profile' not in st.session_state:
        st.warning("⚠️ Please complete the **📝 Risk Questionnaire** first to get your personalised recommendation.")
        st.info("Go to **📝 Risk Questionnaire** in the sidebar to answer 10 questions and get your risk profile.")
        st.markdown("---")
        st.markdown("### Or select a profile manually to explore:")
        manual_profile = st.selectbox("Select Risk Profile:", ["Conservative", "Moderate", "Aggressive"])
        if manual_profile == "Conservative":
            profile, score, p2p_rec, fd_pct, bond_pct, mf_pct = "Conservative", 25, 5, 55, 25, 10
        elif manual_profile == "Moderate":
            profile, score, p2p_rec, fd_pct, bond_pct, mf_pct = "Moderate", 50, 12, 40, 25, 23
        else:
            profile, score, p2p_rec, fd_pct, bond_pct, mf_pct = "Aggressive", 75, 22, 25, 20, 33
    else:
        profile = st.session_state['risk_profile']
        score = st.session_state['risk_score']
        p2p_rec = st.session_state['p2p_rec']
        fd_pct = st.session_state['fd_pct']
        bond_pct = st.session_state['bond_pct']
        mf_pct = st.session_state['mf_pct']

    emoji_map = {"Conservative": "🟢", "Moderate": "🟡", "Aggressive": "🔴"}
    st.markdown(f"### {emoji_map[profile]} Profile: **{profile}** | Risk Score: **{score}/100**")
    st.markdown("---")

    # ── Efficient Frontier Visualisation ─────────────────────────────────────
    st.markdown("### 📈 Efficient Frontier — Where Your Portfolio Sits")

    np.random.seed(42)
    n_sim = 3000
    assets = {
        'FD': (0.069, 0.003),
        'Bond': (0.071, 0.018),
        'MF_Corp': (0.075, 0.020),
        'MF_Gilt': (0.073, 0.025),
        'P2P_A': (0.0215, 0.0403),
        'P2P_B': (0.0208, 0.0638),
    }
    mus = np.array([v[0] for v in assets.values()])
    sigs = np.array([v[1] for v in assets.values()])
    cov = np.diag(sigs**2)

    ret_arr, risk_arr, sharpe_arr = [], [], []
    for _ in range(n_sim):
        w = np.random.dirichlet(np.ones(6))
        r = np.dot(w, mus)
        s = np.sqrt(w @ cov @ w)
        ret_arr.append(r*100)
        risk_arr.append(s*100)
        sharpe_arr.append((r - 0.068)/s)

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=risk_arr, y=ret_arr, mode='markers',
        marker=dict(color=sharpe_arr, colorscale='RdYlGn', size=4, opacity=0.4,
                    colorbar=dict(title='Sharpe Ratio', thickness=12)),
        name='Portfolio Combinations', showlegend=False
    ))

    # FD benchmark line
    fig.add_hline(y=6.8, line_dash="dash", line_color="navy",
                  annotation_text="SBI FD Rate (6.8%)", annotation_position="top right")

    # Optimal portfolio star
    fig.add_trace(go.Scatter(x=[0.38], y=[7.01], mode='markers+text',
        marker=dict(symbol='star', size=20, color='gold', line=dict(color='black', width=1.5)),
        text=['Optimal Portfolio (Max Sharpe)'], textposition='top right',
        name='Optimal Portfolio (0% P2P)'))

    # Your portfolio dot
    exp_return = (fd_pct*0.069 + bond_pct*0.071 + mf_pct*0.075 + p2p_rec*0.0215) / 100
    exp_risk = (fd_pct*0.003 + bond_pct*0.018 + mf_pct*0.020 + p2p_rec*0.0403) / 100
    fig.add_trace(go.Scatter(x=[exp_risk*100], y=[exp_return*100], mode='markers+text',
        marker=dict(symbol='diamond', size=18, color='royalblue', line=dict(color='black', width=1.5)),
        text=[f'Your Portfolio ({profile})'], textposition='top right',
        name=f'Your {profile} Portfolio'))

    fig.update_layout(
        title='Efficient Frontier — 3,000 Random Portfolio Simulations',
        xaxis_title='Risk — Standard Deviation of Returns (%)',
        yaxis_title='Expected Annual Return (%)',
        height=480,
        legend=dict(orientation='h', yanchor='bottom', y=-0.25)
    )
    st.plotly_chart(fig, use_container_width=True)

    # ── Sharpe Ratio Comparison ───────────────────────────────────────────────
    st.markdown("### 📊 Sharpe Ratio: All Assets Compared")
    sharpe_data = pd.DataFrame({
        'Asset': ['Debt MF Corp', 'FD 3yr', 'Debt MF Low Dur', 'Debt MF Gilt', 'Govt Bond', 'FD 1yr',
                  'P2P Grade C', 'P2P Grade D', 'P2P Grade B', 'P2P Grade E', 'P2P Grade F', 'P2P Grade A'],
        'Sharpe': [0.350, 0.333, 0.333, 0.200, 0.167, 0.000,
                   -0.673, -0.692, -0.740, -0.851, -0.942, -1.155],
        'Type': ['Traditional']*6 + ['P2P']*6
    }).sort_values('Sharpe')

    colors = ['#E74C3C' if s < 0 else '#28a745' for s in sharpe_data['Sharpe']]
    fig2 = go.Figure(go.Bar(
        x=sharpe_data['Sharpe'], y=sharpe_data['Asset'],
        orientation='h', marker_color=colors,
        text=[f'{s:.3f}' for s in sharpe_data['Sharpe']],
        textposition='outside'
    ))
    fig2.add_vline(x=0, line_color='black', line_width=1.5)
    fig2.update_layout(
        title='Sharpe Ratio Comparison — P2P vs Traditional Fixed Income<br><sup>All P2P grades negative = worse than FD on risk-adjusted basis</sup>',
        xaxis_title='Sharpe Ratio (higher = better)',
        height=450,
        margin=dict(l=160)
    )
    st.plotly_chart(fig2, use_container_width=True)

    st.markdown("---")

    # ── Three profile comparison ──────────────────────────────────────────────
    st.markdown("### 👥 Compare All Three Client Profiles")
    profiles_data = pd.DataFrame({
        'Profile': ['Conservative', 'Moderate', 'Aggressive'],
        'P2P %': [5, 12, 22],
        'FD %': [55, 40, 25],
        'Bond %': [25, 25, 20],
        'MF %': [10, 23, 33],
        'Expected Return': [6.76, 6.84, 6.91],
        'Risk %': [0.42, 0.52, 0.68],
        'Sharpe': [0.38, 0.31, 0.16]
    })

    highlight = profiles_data['Profile'] == profile
    fig3 = go.Figure()
    for col, color in zip(['FD %', 'Bond %', 'MF %', 'P2P %'],
                           ['#1F4E79', '#28a745', '#2E86AB', '#E74C3C']):
        fig3.add_trace(go.Bar(name=col, x=profiles_data['Profile'],
                              y=profiles_data[col], marker_color=color))
    fig3.update_layout(barmode='stack', title='Portfolio Allocation by Client Profile',
                       yaxis_title='Allocation (%)', height=380)
    st.plotly_chart(fig3, use_container_width=True)

    st.dataframe(
        profiles_data[['Profile','P2P %','Expected Return','Risk %','Sharpe']].style
        .highlight_between(subset=['Profile'], left=profile, right=profile),
        use_container_width=True, hide_index=True
    )

    st.markdown("---")
    st.markdown("""
    ### ⚠️ Important Research Disclaimer

    **Research Finding (Capstone Study, 2024):**
    The Efficient Frontier analysis using 15,000 Monte Carlo simulations finds the **mathematically optimal Indian HNI portfolio has 0% P2P allocation** (76.2% FD, 12% Debt MF Corp, 6.3% Govt Bond, 5.5% Gilt MF) achieving Sharpe Ratio of 0.549.

    **Why does this tool still show P2P allocation?**
    In practice, some HNI clients specifically request P2P exposure for diversification or yield enhancement. This tool shows what such a portfolio looks like — while clearly indicating it is sub-optimal from a Sharpe Ratio perspective.

    **Bottom Line for Wealth Managers:**
    - Never recommend P2P as primary fixed income instrument
    - If client insists: Grade A/B only, maximum 8–10% for conservative, up to 22–27% for aggressive
    - Always show the client the negative Sharpe Ratio data before recommending

    *Source: LendingClub dataset 2007–2018, 1,00,000 loans | RBI & AMFI benchmarks 2023–24*
    """)
