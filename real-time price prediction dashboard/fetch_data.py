
import yfinance as yf

def get_data(symbol='RELIANCE.NS', period='1mo', interval='1h'):
    data = yf.download(symbol, period=period, interval=interval)
    return data
