import streamlit as st

st.set_page_config(
    page_title="P2P Wealth Advisor | Manjiri Kukde",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(135deg, #1F4E79, #2E86AB);
        padding: 2rem;
        border-radius: 12px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background: white;
        border: 1px solid #e0e0e0;
        border-radius: 10px;
        padding: 1.2rem;
        text-align: center;
        box-shadow: 0 2px 8px rgba(0,0,0,0.08);
    }
    .risk-badge-conservative {
        background: #d4edda;
        color: #155724;
        padding: 0.4rem 1.2rem;
        border-radius: 20px;
        font-weight: bold;
        font-size: 1.1rem;
    }
    .risk-badge-moderate {
        background: #fff3cd;
        color: #856404;
        padding: 0.4rem 1.2rem;
        border-radius: 20px;
        font-weight: bold;
        font-size: 1.1rem;
    }
    .risk-badge-aggressive {
        background: #f8d7da;
        color: #721c24;
        padding: 0.4rem 1.2rem;
        border-radius: 20px;
        font-weight: bold;
        font-size: 1.1rem;
    }
    .section-header {
        background: #f8f9fa;
        border-left: 4px solid #1F4E79;
        padding: 0.8rem 1rem;
        border-radius: 0 8px 8px 0;
        margin: 1rem 0;
        font-weight: bold;
        color: #1F4E79;
    }
    .finding-box {
        background: #e8f4fd;
        border: 1px solid #bee3f8;
        border-radius: 8px;
        padding: 1rem;
        margin: 0.5rem 0;
    }
    .warning-box {
        background: #fff3cd;
        border: 1px solid #ffc107;
        border-radius: 8px;
        padding: 1rem;
        margin: 0.5rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
<div class="main-header">
    <h1>🏦 P2P Lending Wealth Advisor</h1>
    <p style="font-size: 1.1rem; margin: 0;">
        Peer-to-Peer Lending in Wealth Management: A Risk, Return & Investor Behavior Analytics Study
    </p>
    <p style="font-size: 0.9rem; margin-top: 0.5rem; opacity: 0.85;">
        PGDM Capstone Project | Manjiri Kukde | Welingkar Institute of Management
    </p>
</div>
""", unsafe_allow_html=True)

# Sidebar navigation
st.sidebar.image("https://upload.wikimedia.org/wikipedia/commons/thumb/8/84/WeSchool_logo.png/320px-WeSchool_logo.png", width=200)
st.sidebar.markdown("---")
st.sidebar.markdown("### 📋 Navigation")

page = st.sidebar.radio(
    "Select Section",
    [
        "🏠 Home",
        "📝 Risk Questionnaire",
        "💼 Portfolio Recommendation",
        "🔍 Loan Screener",
        "📊 Research Dashboard",
        "🇮🇳 India P2P Context"
    ]
)

st.sidebar.markdown("---")
st.sidebar.markdown("""
**📌 About This Tool**  
This application translates research findings from a capstone study of 1,00,000 LendingClub loans into a practical wealth management advisory tool for Indian HNI clients.

**Key Finding:**  
All P2P grades have negative Sharpe Ratios vs Indian FD rates.

**Research by:** Manjiri Kukde  
**Faculty Guide:** Prof. Dr. Sangeetha Rajesh
""")

# Route pages
if page == "🏠 Home":
    from pages import home
    home.show()
elif page == "📝 Risk Questionnaire":
    from pages import questionnaire
    questionnaire.show()
elif page == "💼 Portfolio Recommendation":
    from pages import portfolio
    portfolio.show()
elif page == "🔍 Loan Screener":
    from pages import screener
    screener.show()
elif page == "📊 Research Dashboard":
    from pages import dashboard
    dashboard.show()
elif page == "🇮🇳 India P2P Context":
    from pages import india
    india.show()
