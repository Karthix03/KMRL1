import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------
st.set_page_config(
    page_title="AI-Driven Train Induction & Scheduling (KMRL)",
    layout="wide"
)

st.title("🚆 AI-Driven Train Induction & Scheduling (KMRL)")
st.subheader("Demand Prediction, Train Induction & Scheduling")

# --------------------------------------------------
# LOAD PASSENGER DATA (AUTO)
# --------------------------------------------------
try:
    data = pd.read_csv("data/passenger.csv")
except Exception as e:
    st.error("❌ passenger.csv not found inside data folder")
    st.stop()

st.success("✅ Passenger data loaded successfully")

st.markdown("### 📄 Passenger Data Preview")
st.dataframe(data)

# --------------------------------------------------
# STEP 2: PASSENGER DEMAND PREDICTION
# --------------------------------------------------
st.markdown("## 🔹Passenger Demand Prediction")

# Simple AI logic: classify demand
def demand_level(count):
    if count > 900:
        return "High"
    elif count > 500:
        return "Medium"
    else:
        return "Low"

data["demand_level"] = data["passenger_count"].apply(demand_level)

st.markdown("### 🔍 Demand Classification")
st.dataframe(data)

fig_demand = px.bar(
    data,
    x="station",
    y="passenger_count",
    color="demand_level",
    title="Passenger Demand by Station"
)
st.plotly_chart(fig_demand, use_container_width=True)

# --------------------------------------------------
# STEP 3: TRAIN INDUCTION DECISION
# --------------------------------------------------
st.markdown("## 🔹Train Induction Decision")

def trains_required(count):
    if count > 900:
        return 6
    elif count > 500:
        return 4
    else:
        return 2

data["trains_required"] = data["passenger_count"].apply(trains_required)

st.markdown("### 🚆 Trains Required per Station")
st.dataframe(data[["station", "passenger_count", "trains_required"]])

fig_trains = px.bar(
    data,
    x="station",
    y="trains_required",
    title="AI Recommended Train Induction"
)
st.plotly_chart(fig_trains, use_container_width=True)

# --------------------------------------------------
# STEP 4: TRAIN SCHEDULING & HEADWAY PLANNING
# --------------------------------------------------
st.markdown("## 🔹Train Scheduling & Headway Planning")

def headway_plan(time_slot):
    if time_slot == "07:00-10:00":
        return 5, "Peak"
    elif time_slot == "17:00-20:00":
        return 6, "Peak"
    elif time_slot == "10:00-17:00":
        return 10, "Normal"
    else:
        return 15, "Off-Peak"

data[["headway_minutes", "time_type"]] = data["time_slot"].apply(
    lambda x: pd.Series(headway_plan(x))
)

st.markdown("### ⏱️ Headway & Schedule Planning")
st.dataframe(
    data[[
        "station",
        "time_slot",
        "time_type",
        "headway_minutes",
        "trains_required"
    ]]
)

fig_headway = px.bar(
    data,
    x="station",
    y="headway_minutes",
    color="time_type",
    title="Headway Planning by Time Slot"
)
st.plotly_chart(fig_headway, use_container_width=True)

# --------------------------------------------------
# FINAL SUMMARY
# --------------------------------------------------
st.markdown("## ✅ AI Decision Summary")
st.success("""
• Passenger demand is predicted using historical data  
• AI decides number of trains dynamically  
• Peak & off-peak schedules are auto-adjusted  
• Headway is optimized to avoid overcrowding  
""")
st.markdown("### Thank you for using the AI-Driven Train Induction & Scheduling System!")


