import sys, os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import streamlit as st

st.set_page_config("Time Series Analysis with Cryptocurrency", layout="wide")

st.title("📊 Time Series Analysis with Cryptocurrency")
st.subheader("Real-time Crypto Forecast Dashboard")

st.success("App loaded successfully. Core system is running.")

# ---------- SAFE IMPORTS ----------
try:
    from core.data_pipeline import load_data
    from core.modeling import run_models
    from core.visualization import chart
    from core.evaluation import calculate_risk
    st.info("All modules imported correctly.")
except Exception as e:
    st.error("Module Import Error")
    st.code(str(e))
    st.stop()

# ---------- UI CONTROLS ----------
symbol = st.selectbox("Select Cryptocurrency", ["BTC-USD", "ETH-USD", "BNB-USD"])
period = st.selectbox("Select Period", ["6mo", "1y", "2y"])

# ---------- LOAD DATA ----------
try:
    data = load_data(symbol, period)
    st.success("Crypto data loaded.")
except Exception as e:
    st.error("Data loading failed")
    st.code(str(e))
    st.stop()

# ---------- FORECAST ----------
try:
    forecasts = run_models(data)
    st.success("Forecast generated.")
except Exception as e:
    st.error("Forecast failed")
    st.code(str(e))
    st.stop()

# ---------- VISUALIZATION ----------
try:
    fig = chart(data, forecasts)
    st.plotly_chart(fig, use_container_width=True)
except Exception as e:
    st.error("Visualization failed")
    st.code(str(e))
    st.stop()

# ---------- RISK & VOLATILITY ----------
try:
    avg_volatility, risk = calculate_risk(data)

    st.subheader("📉 Market Risk Analysis")
    col1, col2 = st.columns(2)
    col1.metric("Average Volatility", avg_volatility)
    col2.metric("Risk Level", risk)
except Exception as e:
    st.warning("Risk analysis unavailable")
    st.code(str(e))
