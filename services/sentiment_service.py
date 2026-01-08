from textblob import TextBlob

def get_sentiment(symbol):
    text = f"{symbol} crypto market outlook"
    return TextBlob(text).sentiment.polarity
