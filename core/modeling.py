from models.arima import forecast as arima
from config import FORECAST_DAYS

def run_models(data):
    return {
        "ARIMA": arima(data["Close"], FORECAST_DAYS)
    }
