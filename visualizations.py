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