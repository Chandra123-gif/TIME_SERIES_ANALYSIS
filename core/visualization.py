import plotly.graph_objects as go
import pandas as pd

def chart(data, forecasts):
    fig = go.Figure()

    # Plot historical prices
    fig.add_trace(go.Scatter(
        x=data.index,
        y=data["Close"],
        mode="lines",
        name="Actual"
    ))

    # Create future dates for forecast
    last_date = data.index[-1]
    forecast_len = len(list(forecasts.values())[0])
    future_dates = pd.date_range(start=last_date, periods=forecast_len+1, freq="D")[1:]

    for name, values in forecasts.items():
        fig.add_trace(go.Scatter(
            x=future_dates,
            y=values,
            mode="lines",
            name=name
        ))

    fig.update_layout(
        title="Cryptocurrency Price Forecast",
        xaxis_title="Date",
        yaxis_title="Price",
        template="plotly_dark"
    )

    return fig
