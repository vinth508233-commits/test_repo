import streamlit as st
import pandas as pd
import numpy as np

# Title and description
st.title("📊 Simple Dashboard Example")
st.write("This dashboard shows random data and basic interactivity.")

# Sidebar input
st.sidebar.header("User Input")
num_points = st.sidebar.slider("Select number of data points", 10, 100, 50)

# Generate random data
data = pd.DataFrame({
    'x': np.arange(num_points),
    'y': np.random.randn(num_points)
})

# Display metrics
st.metric(label="Max Value", value=f"{data['y'].max():.2f}")
st.metric(label="Min Value", value=f"{data['y'].min():.2f}")

# Line chart
st.line_chart(data.set_index('x'))

# Data table
st.subheader("Raw Data")
st.dataframe(data)