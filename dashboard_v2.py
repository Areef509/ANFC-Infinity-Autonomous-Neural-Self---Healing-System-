import streamlit as st
import requests
import pandas as pd
import time
from datetime import datetime
import plotly.graph_objects as go

API_URL = "http://127.0.0.1:5000/all-systems"

st.set_page_config(layout="wide")

st.title("🛡️ ANFC - SELF HEALING AIOPS SYSTEM")

# ======================
# SESSION STATE
# ======================
if "history" not in st.session_state:
    st.session_state.history = {}

if "alerts" not in st.session_state:
    st.session_state.alerts = []

# ======================
# FETCH DATA
# ======================
def get_data():
    try:
        return requests.get(API_URL).json()
    except:
        return None

data = get_data()

if data is None:
    st.error("❌ API NOT RUNNING")
    st.stop()

# ======================
# GLOBAL STATUS
# ======================
if any(v["risk"] == "HIGH" for v in data.values()):
    st.error("🚨 CRITICAL SYSTEM DETECTED")
else:
    st.success("✅ ALL SYSTEMS STABLE")

# ======================
# SYSTEM LOOP
# ======================
for host, info in data.items():

    st.subheader(f"💻 {host}")

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("CPU", f"{info['cpu']}%")
    c2.metric("Memory", f"{info['memory']}%")
    c3.metric("Disk", f"{info['disk']}%")
    c4.metric("Latency", f"{info['latency']} ms")

    # Risk color
    if info["risk"] == "HIGH":
        st.error("🔴 HIGH RISK")
    elif info["risk"] == "MEDIUM":
        st.warning("🟠 MEDIUM RISK")
    else:
        st.success("🟢 LOW RISK")

    st.write(f"🧠 Root Cause: {info['root_cause']}")
    st.write(f"⚙️ Action: {info['action']}")
    st.write(f"🚀 Execution: {info['execution']}")

    # ======================
    # GRAPH
    # ======================
    if host not in st.session_state.history:
        st.session_state.history[host] = []

    st.session_state.history[host].append(info["cpu"])

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        y=st.session_state.history[host],
        mode="lines",
        name="CPU"
    ))

    fig.update_layout(
        title=f"{host} CPU Live",
        template="plotly_dark",
        height=250
    )

    st.plotly_chart(fig, use_container_width=True)

    # ======================
    # ALERT SYSTEM
    # ======================
    if info["risk"] != "LOW":
        alert = f"{datetime.now().strftime('%H:%M:%S')} | {host} → {info['risk']} → {info['root_cause']}"
        if alert not in st.session_state.alerts:
            st.session_state.alerts.append(alert)

    st.divider()

# ======================
# ALERT PANEL
# ======================
st.subheader("🚨 Alerts")

for a in st.session_state.alerts[-10:][::-1]:
    st.error(a)

# ======================
# AUTO REFRESH
# ======================
time.sleep(1)
st.rerun()