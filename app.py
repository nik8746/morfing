import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import random
import time

st.set_page_config(
    page_title="Morphing Airfoil Control Dashboard",
    layout="wide"
)

st.title("✈️ Morphing Airfoil with Adaptive Camber Control")

# --------------------------
# SIDEBAR
# --------------------------

st.sidebar.header("PID Controller")

kp = st.sidebar.slider("Kp",0.0,10.0,2.0)
ki = st.sidebar.slider("Ki",0.0,10.0,1.0)
kd = st.sidebar.slider("Kd",0.0,10.0,0.5)

flight_mode = st.sidebar.selectbox(
    "Flight Mode",
    ["Takeoff","Cruise","Landing"]
)

# --------------------------
# SENSOR DATA SIMULATION
# --------------------------

pressure1 = random.uniform(90,120)
pressure2 = random.uniform(80,110)
pressure3 = random.uniform(70,100)

desired_pressure = 85

average_pressure = (
    pressure1 +
    pressure2 +
    pressure3
)/3

error = desired_pressure - average_pressure

pid_output = (
    kp*error +
    ki*(error*0.1) +
    kd*(error*0.05)
)

leading_servo = np.clip(
    45 + pid_output,
    0,
    90
)

trailing_servo = np.clip(
    45 + pid_output,
    0,
    90
)

camber = (
    leading_servo +
    trailing_servo
)/2

# --------------------------
# TOP METRICS
# --------------------------

col1,col2,col3,col4 = st.columns(4)

col1.metric(
    "Sensor P1",
    f"{pressure1:.2f} Pa"
)

col2.metric(
    "Sensor P2",
    f"{pressure2:.2f} Pa"
)

col3.metric(
    "Sensor P3",
    f"{pressure3:.2f} Pa"
)

col4.metric(
    "Camber",
    f"{camber:.1f}%"
)

# --------------------------
# SECOND ROW
# --------------------------

col5,col6,col7,col8 = st.columns(4)

col5.metric(
    "Leading Servo",
    f"{leading_servo:.1f}°"
)

col6.metric(
    "Trailing Servo",
    f"{trailing_servo:.1f}°"
)

col7.metric(
    "PID Error",
    f"{error:.2f}"
)

col8.metric(
    "PID Output",
    f"{pid_output:.2f}"
)

# --------------------------
# PRESSURE DISTRIBUTION
# --------------------------

st.subheader("Pressure Distribution Along Airfoil")

sensor_positions = [0.2,0.5,0.8]

pressure_values = [
    pressure1,
    pressure2,
    pressure3
]

fig1,ax1 = plt.subplots()

ax1.plot(
    sensor_positions,
    pressure_values,
    marker='o'
)

ax1.set_xlabel("Chord Position")
ax1.set_ylabel("Pressure (Pa)")
ax1.grid(True)

st.pyplot(fig1)

# --------------------------
# MORPHING AIRFOIL SHAPE
# --------------------------

st.subheader("Live Morphing Airfoil Shape")

x = np.linspace(0,1,100)

y = (
    camber/100
)*np.sin(np.pi*x)

fig2,ax2 = plt.subplots(figsize=(10,3))

ax2.plot(x,y,linewidth=4)

ax2.set_title(
    "NACA0012 Morphing Profile"
)

ax2.grid(True)

st.pyplot(fig2)

# --------------------------
# SYSTEM STATUS
# --------------------------

st.subheader("System Status")

if error > 5:
    st.warning(
        "Camber correction required"
    )
else:
    st.success(
        "Wing operating optimally"
    )

# --------------------------
# DATA TABLE
# --------------------------

st.subheader("Live Data")

df = pd.DataFrame({
    "Sensor":[
        "P1",
        "P2",
        "P3"
    ],
    "Pressure":[
        pressure1,
        pressure2,
        pressure3
    ]
})

st.dataframe(df)

# --------------------------
# CFD SECTION
# --------------------------

st.subheader(
    "CFD Analysis Section"
)

st.info(
    "Future integration with ANSYS Fluent results."
)

# --------------------------
# DOWNLOAD DATA
# --------------------------

csv = df.to_csv(
    index=False
)

st.download_button(
    "Download Data",
    csv,
    "sensor_data.csv",
    "text/csv"
)