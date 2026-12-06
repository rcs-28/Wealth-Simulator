import streamlit as st

from calculations import (
    calculateFutureSIP,
    generateYearly,
    calculateWealth,
    milestoneCalculator,
    calculateAsset,
    calculateBuyOrInvest
)

from visualizations import (
    wealthComparisonChart,
    goalPlannerChart,
    opportunityCostChart
)

st.set_page_config(
    page_title="Wealth Planning Simulator",
    page_icon="💰",
    layout="wide"
)

st.title("Wealth Planning Simulator")
st.caption("")

currentAge = st.sidebar.number_input(
    "Current Age",
    min_value=18,
    max_value=65,
    value=None,
    placeholder="Enter your age : ",
    step=1
)

monthlyInvestment = st.sidebar.number_input(
    "Monthly Savings",
    min_value=0,
    value=None,
    placeholder="Enter monthly savings : ",
    step=500
)

duration = st.sidebar.slider(
    "Investment",
    min_value=1,
    max_value=30,
    value=10
)

tab1, tab2, tab3 = st.tabs([
    "30 Year Wealth Builder",
    "Goal Based Plan",
    "Buy or Invest"
])
