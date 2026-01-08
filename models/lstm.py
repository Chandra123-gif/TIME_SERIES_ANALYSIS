import numpy as np
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense

def forecast(series):
    data = np.array(series).reshape(-1,1)
    X, y = data[:-1], data[1:]

    model = Sequential([
        LSTM(50, return_sequences=True, input_shape=(1,1)),
        LSTM(50),
        Dense(1)
    ])

    model.compile(optimizer="adam", loss="mse")
    model.fit(X.reshape(-1,1,1), y, epochs=5, verbose=0)

    return model.predict(X[-30:].reshape(-1,1,1)).flatten()
