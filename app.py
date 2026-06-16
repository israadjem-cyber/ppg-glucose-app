import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.title("🫀 PPG Glucose Estimation Project")

st.write("This is a demo dashboard for your CNN project")

# Metrics
st.metric("R² Score", "0.98")
st.metric("MAE", "3.9 mg/dL")
st.metric("MARD", "3.2 %")

# Fake prediction plot
y_true = np.random.randn(100)
y_pred = y_true + np.random.normal(0, 0.2, 100)

fig, ax = plt.subplots()
ax.scatter(y_true, y_pred)
ax.set_xlabel("True")
ax.set_ylabel("Predicted")

st.pyplot(fig)
