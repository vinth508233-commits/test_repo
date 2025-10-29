def predict(df):
    latest = df.iloc[-1]
    if latest['Close'] > latest['SMA_20'] and latest['RSI'] < 70 and latest['MACD'] > latest['MACD_signal']:
        return "📈 Likely to increase"
    elif latest['Close'] < latest['SMA_20'] and latest['RSI'] > 30 and latest['MACD'] < latest['MACD_signal']:
        return "📉 Likely to decrease"
    else:
        return "⚖️ Sideways or uncertain"
