import yfinance as yf
from services.sentiment_service import get_sentiment

def load_data(symbol, period):
    df = yf.download(symbol, period=period)
    df.dropna(inplace=True)
    df["sentiment"] = get_sentiment(symbol)
    return df
