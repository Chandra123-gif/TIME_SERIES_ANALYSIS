from statsmodels.tsa.arima.model import ARIMA

def forecast(series, days):
    model = ARIMA(series, order=(5,1,0))
    fitted = model.fit()
    return fitted.forecast(days)
