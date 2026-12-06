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

with tab1:
    if currentAge is not None and monthlyInvestment is not None:
        
        scenarios = calculateWealth(
            monthlyInvestment,
            duration
        )

        st.subheader("Wealth Growth Projection")

        chart = wealthComparisonChart(scenarios)

        st.plotly_chart(chart, use_container_width=True)

        milestones = milestoneCalculator(
            scenarios["nifty"]
        )

        st.subheader("Financial Milestone")

        col1, col2, col3, col4, col5 = st.columns(5)

        targets = [1000000, 2500000, 5000000, 7500000, 10000000]
        columns = [col1, col2, col3, col4, col5]

        for target, column in zip(targets, columns):
            year = milestones[target]

            with column:
                st.metric(
                    label=f"{target / 100000:.0f} Lakh",
                    value=f"Age {currentAge + year}" if year is not None else "Not reached"
                )

    else:
        st.info("Enter your age and savings")   

with tab2:
    st.subheader("Goal Based Plan")

    currentPrice = st.number_input(
        "Current Asset Price",
        min_value=1000,
        value=None,
        placeholder="Currest Asset Price",
        step=10000
    )

    purchaseDuration = st.slider(
        "Plan to purchase",
        min_value=1,
        max_value=30,
        value=5
    )

    if currentPrice is not None:
        result = calculateAsset(
            currentPrice,
            purchaseDuration
        )

        col1, col2, col3 = st.columns(3)
    
        col1.metric(
            "Future Asset Price (est.)",
            f"{result['futurePrice']:,.2f}"
        )

        col2.metric(
            "Required Monthly Savings",
            f"{result['monthlySavings']:,.2f}"
        )

        col3.metric(
            "Required Daily Savings",
            f"{result['dailySavings']:,.2f}"
        )

        chart = goalPlannerChart(currentPrice, result)

        st.plotly_chart(chart, use_container_width=True)

    else:
        st.info("Enter Price!")

with tab3:
    st.subheader("Buy or Invest")

    lumpSum = st.number_input(
        "Lump Sum Amount",
        min_value=1000,
        value=None,
        placeholder="Enter the amount : ",
        step=10000
    )

    monthlySIP = st.number_input(
        "Monthly SIP",
        min_value=0,
        value=None,
        placeholder="Enter monthly SIP amount : ",
        step=500
    )

    investmentDuration = st.slider(
        "Investment Duration",
        min_value=1,
        max_value=30,
        value=10
    )

    if lumpSum is not None and monthlySIP is not None:
        result = calculateBuyOrInvest(
            lumpSum,
            monthlySIP,
            12,
            investmentDuration
        )

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Lump Sum Future Value",
            f"{result['lumpSumfutureValue']:,.2f}"
        )

        col2.metric(
            "Buy Scenario",
            f"{result['buy']:,.2f}"
        )

        col3.metric(
            "Invest Scenario",
            f"{result['invest']:,.2f}"
        )

        st.metric(
            "Opportunity Cost",
            f"{result['opportunityCost']:,.2f}"
        )

        chart = opportunityCostChart(result)

        st.plotly_chart(chart, use_container_width=True)

    else:
        st.info("Enter Amount!")

