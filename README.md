# 🏦 P2P Lending Wealth Advisor — Manjiri Kukde Capstone

## What This App Does
A complete web application that:
1. Asks investors 10 financial questions to classify their risk profile
2. Recommends the right % of P2P allocation in their portfolio
3. Lets wealth managers screen individual P2P loans for default risk
4. Shows complete research dashboard from the capstone study
5. Compares Indian P2P platforms vs LendingClub findings

---

## 📁 Folder Structure
```
p2p_advisor/
├── app.py                  ← Main file (run this)
├── requirements.txt        ← Libraries to install
├── README.md               ← This file
└── pages/
    ├── __init__.py
    ├── home.py             ← Home page
    ├── questionnaire.py    ← Risk questionnaire (MAIN FEATURE)
    ├── portfolio.py        ← Portfolio recommendation
    ├── screener.py         ← Loan screener tool
    ├── dashboard.py        ← Research dashboard
    └── india.py            ← India P2P context
```

---

## 🚀 HOW TO RUN — STEP BY STEP

### METHOD 1: PyCharm (your computer)

**Step 1: Install Python**
- Go to https://www.python.org/downloads/
- Download Python 3.10 or higher
- During installation, CHECK the box "Add Python to PATH"

**Step 2: Open PyCharm**
- Open PyCharm
- Click "Open" and select the `p2p_advisor` folder

**Step 3: Open Terminal in PyCharm**
- At the bottom of PyCharm, click "Terminal"
- You will see a black command prompt

**Step 4: Install libraries**
- Type this and press Enter:
```
pip install streamlit plotly pandas numpy
```
- Wait for installation to complete (takes 2-3 minutes)

**Step 5: Run the app**
- In the terminal, type:
```
streamlit run app.py
```
- A browser window will automatically open with your app!

**Step 6: Use the app**
- The app opens at http://localhost:8501
- Navigate using the left sidebar
- Start with "📝 Risk Questionnaire"

---

### METHOD 2: Deploy Online (FREE — so anyone can use it)

**Step 1: Create free accounts**
- Go to https://github.com and create account
- Go to https://streamlit.io and create account (use same email)

**Step 2: Upload to GitHub**
- In GitHub, click "New repository"
- Name it: p2p-wealth-advisor
- Click "Upload files"
- Upload the entire p2p_advisor folder

**Step 3: Deploy on Streamlit Cloud**
- Go to https://share.streamlit.io
- Click "New app"
- Select your GitHub repository: p2p-wealth-advisor
- Main file path: app.py
- Click "Deploy"
- Wait 2-3 minutes
- Your app will be live at: https://[yourname]-p2p-wealth-advisor.streamlit.app

**Step 4: Share the link**
- Copy the URL and share with:
  - Your faculty guide
  - Your report
  - LinkedIn (great for job applications!)

---

## 📱 What Each Page Does

### 📝 Risk Questionnaire (MAIN FEATURE)
- 10 questions covering: investment horizon, income stability, loss tolerance, debt situation, investment knowledge, P2P familiarity
- Each question has 4 options with different risk scores
- Total score out of 100 determines profile
- Conservative (0-35) → 5% P2P recommended
- Moderate (36-65) → 12% P2P recommended
- Aggressive (66-100) → 22% P2P recommended

### 💼 Portfolio Recommendation
- Shows your personalised portfolio allocation pie chart
- Efficient Frontier visualisation showing where your portfolio sits
- Sharpe Ratio comparison of all assets
- Expected return, risk, and Sharpe Ratio for your portfolio

### 🔍 Loan Screener
- Enter: grade, interest rate, FICO score, DTI, income, employment years
- Get: default probability % with colour-coded gauge
- Get: SHAP-style feature impact chart showing what drives the risk
- Get: Recommend / Avoid decision with explanation

### 📊 Research Dashboard
- Full EDA charts from capstone study
- ML model comparison table and ROC-AUC chart
- Feature importance (what predicts default most)
- Sharpe Ratio comparison all assets
- Hypothesis testing results

### 🇮🇳 India P2P Context
- RBI NBFC-P2P regulatory framework
- Faircent vs LenDenClub vs LendingClub comparison
- Why Indian FD rate changes the investment conclusion
- Recommendations for Indian P2P investors

---

## ❓ Troubleshooting

**Problem: "streamlit is not recognised"**
Solution: Type `pip install streamlit` and try again

**Problem: App doesn't open automatically**
Solution: Open Chrome and go to http://localhost:8501

**Problem: Error about missing module**
Solution: Run `pip install streamlit plotly pandas numpy` again

**Problem: PyCharm shows red lines under imports**
Solution: Go to File → Settings → Project → Python Interpreter → Add packages

---

## 📌 Research Details

| Item | Details |
|---|---|
| Dataset | LendingClub 2007–2018Q4 (Kaggle) |
| Sample Size | 1,00,000 loans, 25 features |
| Best ML Model | XGBoost (ROC-AUC: 85.2%) |
| Key Finding | All P2P grades: negative Sharpe vs Indian FD |
| Optimal Portfolio | 76.2% FD + 12% Debt MF + 6.3% Bond (0% P2P) |
| Risk-Free Rate | SBI FD 6.8% (2023–24) |

**Research by:** Manjiri Kukde | PGDM RBA 2024-26  
**Faculty Guide:** Prof. Dr. Sangeetha Rajesh  
**Institution:** Welingkar Institute of Management, Mumbai
