import streamlit as st
from fetch_data import get_data
from indicators import add_indicators
from predictor import predict

st.title("📊 Price Movement Predictor")

symbol = st.text_input("Enter Stock Symbol", value="RELIANCE.NS")
data = get_data(symbol)
data = add_indicators(data)
prediction = predict(data)

st.write(prediction)
st.line_chart(data[['Close', 'SMA_20']])
st.line_chart(data[['RSI']])
st.line_chart(data[['MACD', 'MACD_signal']])
