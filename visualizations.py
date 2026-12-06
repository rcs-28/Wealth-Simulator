import plotly.graph_objects as go

def wealthComparisonChart(scenarios):
    years = list(range(1, len(scenarios["nifty"]) + 1))

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=years,
        y=scenarios["idleCash"],
        mode="lines",
        name="Idle Cash"
    ))

    
    fig.add_trace(go.Scatter(
        x=years,
        y=scenarios["fd"],
        mode="lines",
        name="Fixed Deposit"
    ))

    
    fig.add_trace(go.Scatter(
        x=years,
        y=scenarios["nifty"],
        mode="lines",
        name="Nifty"
    ))

    fig.update_layout(
        title="Wealth Grow Comparison",
        xaxis_title="Investment Duration",
        yaxis_title="Projected Wealth",
        hovermode="x unified"
    )

    return fig

def goalPlannerChart(currentPrice, result):
    fig = go.Figure()

    fig.add_trace(go.Bar(
        x=["Current Asset Price", "Future Asset Price"],
        y=[currentPrice, result["futurePrice"]],
        name="Asset Price"
    ))

    fig.update_layout(
        title="Asset Price",
        xaxis_title="Price Comparison",
        yaxis_title="Price"
    )

    return fig

def opportunityCostChart(result):
    fig = go.Figure()

    fig.add_trace(go.Bar(
        x=["Buy Now", "Invest Lump Sum"],
        y=[
            result["buy"],
            result["invest"]
        ],
        name="Projected Wealth"
    ))

    fig.update_layout(
        title="Wealth Comparison",
        xaxis_title="Scenario",
        yaxis_title="Projected Wealth"
    )

    return fig