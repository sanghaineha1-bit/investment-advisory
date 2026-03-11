import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="AI Investment Advisor", layout="centered")

st.title("AI Risk-Based Investment Advisor")

st.write(
"This fintech tool analyzes financial profile, behavioral risk tolerance, "
"and age to recommend suitable investment options and estimate wealth growth."
)

# -----------------------------------------------------
# BASIC FINANCIAL INFORMATION
# -----------------------------------------------------

st.header("Basic Financial Information")

age = st.number_input("Age", 18, 70)

monthly_income = st.number_input("Monthly Income (₹)", min_value=0)

monthly_expenses = st.number_input("Monthly Expenses (₹)", min_value=0)

monthly_savings = st.number_input("Monthly Savings for Investment (₹)", min_value=0)

dependents = st.selectbox(
"Number of Financial Dependents",
["0","1","2","3 or more"]
)

existing_investments = st.number_input(
"Total Existing Investments (₹)", min_value=0
)

debt = st.number_input(
"Outstanding Loans (₹)", min_value=0
)

# -----------------------------------------------------
# BEHAVIORAL FINANCE QUESTIONS
# -----------------------------------------------------

st.header("Behavioral Risk Assessment")

q1 = st.selectbox(
"If your investment drops 20%, what will you do?",
["Sell immediately","Wait for recovery","Invest more"]
)

q2 = st.selectbox(
"What is your primary investment goal?",
["Capital protection","Regular income","Balanced growth","Wealth creation"]
)

q3 = st.selectbox(
"Investment horizon",
["Less than 3 years","3–5 years","5–10 years","More than 10 years"]
)

q4 = st.selectbox(
"How comfortable are you with market volatility?",
[
"I prefer stable investments",
"Moderate fluctuations are acceptable",
"I am comfortable with high volatility"
]
)

q5 = st.selectbox(
"What percentage of savings are you willing to risk?",
["Less than 10%","10–30%","More than 30%"]
)

q6 = st.selectbox(
"Do you have an emergency fund (6 months expenses)?",
["No","Partially","Yes"]
)

q7 = st.selectbox(
"What is your investment knowledge level?",
["Beginner","Intermediate","Advanced"]
)

q8 = st.selectbox(
"How often do you monitor investments?",
["Rarely","Occasionally","Frequently"]
)

q9 = st.selectbox(
"What return expectation do you have?",
[
"Low but stable returns",
"Moderate returns",
"High returns with higher risk"
]
)

q10 = st.selectbox(
"What would you do during a market crash?",
["Sell investments","Hold investments","Buy more investments"]
)

# -----------------------------------------------------
# ANALYSIS BUTTON
# -----------------------------------------------------

if st.button("Analyze My Investment Profile"):

    risk_score = 0

    score_map = {
        "Sell immediately":1,
        "Wait for recovery":2,
        "Invest more":3,

        "Capital protection":1,
        "Regular income":2,
        "Balanced growth":2,
        "Wealth creation":3,

        "Less than 3 years":1,
        "3–5 years":2,
        "5–10 years":3,
        "More than 10 years":3,

        "I prefer stable investments":1,
        "Moderate fluctuations are acceptable":2,
        "I am comfortable with high volatility":3,

        "Less than 10%":1,
        "10–30%":2,
        "More than 30%":3,

        "No":1,
        "Partially":2,
        "Yes":3,

        "Beginner":1,
        "Intermediate":2,
        "Advanced":3,

        "Rarely":1,
        "Occasionally":2,
        "Frequently":3,

        "Low but stable returns":1,
        "Moderate returns":2,
        "High returns with higher risk":3,

        "Sell investments":1,
        "Hold investments":2,
        "Buy more investments":3
    }

    answers = [q1,q2,q3,q4,q5,q6,q7,q8,q9,q10]

    for ans in answers:
        risk_score += score_map[ans]

    # -----------------------------------------------------
    # INVESTOR TYPE
    # -----------------------------------------------------

    if risk_score <= 15:
        investor_type = "Conservative Investor"
        expected_return = 0.06
        portfolio = {
            "Fixed Deposits":40,
            "Government Bonds":30,
            "Debt Mutual Funds":20,
            "Gold":10
        }

    elif risk_score <= 22:
        investor_type = "Moderate Investor"
        expected_return = 0.10
        portfolio = {
            "Equity Mutual Funds":40,
            "Index Funds":25,
            "Debt Funds":20,
            "Gold":15
        }

    else:
        investor_type = "Aggressive Investor"
        expected_return = 0.14
        portfolio = {
            "Stocks":50,
            "Equity Mutual Funds":30,
            "ETFs":10,
            "Alternatives":10
        }

    # -----------------------------------------------------
    # AGE BASED ALLOCATION
    # -----------------------------------------------------

    equity_allocation = 100 - age
    debt_allocation = age

    st.subheader("Investor Profile")
    st.success(investor_type)

    st.subheader("Age-Based Asset Allocation")

    st.write(f"Equity Allocation: {equity_allocation}%")
    st.write(f"Debt Allocation: {debt_allocation}%")

    # -----------------------------------------------------
    # PORTFOLIO TABLE
    # -----------------------------------------------------

    st.subheader("Recommended Portfolio")

    portfolio_df = pd.DataFrame(
        portfolio.items(),
        columns=["Investment Type","Allocation (%)"]
    )

    st.table(portfolio_df)

    # -----------------------------------------------------
    # SIP FUTURE VALUE CALCULATION
    # -----------------------------------------------------

    years = 10
    months = years * 12

    monthly_return = expected_return / 12

    future_value = monthly_savings * (
        ((1 + monthly_return) ** months - 1) / monthly_return
    )

    st.subheader("Estimated Portfolio Value After 10 Years")

    st.success(f"₹ {future_value:,.0f}")

    st.write(
    "This estimate assumes regular monthly investments and expected market returns "
    "based on the selected risk profile."
    )
