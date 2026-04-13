import streamlit as st
import numpy as np

st.title("Sensor Data Failure & RUL Prediction")

st.markdown("Input sensor readings to get failure prediction and remaining useful life (RUL) estimate.")

sensor1 = st.number_input('Sensor 1 reading (normalized)', min_value=0.0, max_value=1.0, value=0.5)
sensor2 = st.number_input('Sensor 2 reading (normalized)', min_value=0.0, max_value=1.0, value=0.5)
sensor3 = st.number_input('Sensor 3 reading (normalized)', min_value=0.0, max_value=1.0, value=0.5)

if st.button('Predict'):
    # Dummy predictions (replace with your trained models)
    failure_prob = np.random.rand()
    rul = np.random.randint(1, 50)

    st.write(f"**Failure Probability:** {failure_prob:.2f}")
    st.write(f"**Estimated Remaining Useful Life (RUL):** {rul} time units")

    if failure_prob > 0.7:
        st.warning("Alert: High failure risk!")
    else:
        st.success("Failure risk is low.")