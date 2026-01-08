def calculate_risk(data):
    # Calculate market volatility
    avg_volatility = data["Volatility"].mean()

    # Risk classification
    if avg_volatility > 1000:
        risk_level = "High"
    elif avg_volatility > 400:
        risk_level = "Medium"
    else:
        risk_level = "Low"

    return round(avg_volatility, 2), risk_level
