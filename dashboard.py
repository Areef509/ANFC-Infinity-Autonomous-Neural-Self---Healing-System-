import streamlit as st
import requests
import pandas as pd
import json
import os
from datetime import datetime

# =====================================
# PAGE CONFIG
# =====================================
st.set_page_config(
    page_title="ANFC SELF HEALING",
    page_icon="🛡️",
    layout="wide"
)

API_URL = "http://127.0.0.1:5000/predict"

# =====================================
# AUTO REFRESH + STYLE
# =====================================
st.markdown(
    """
    <meta http-equiv="refresh" content="5">

    <style>
    .main {
        background-color:#0e1117;
        color:white;
    }

    .stMetric {
        background:#1c1f26;
        padding:15px;
        border-radius:14px;
        text-align:center;
        box-shadow:0 0 10px rgba(0,255,255,0.12);
    }

    .title-box {
        background:linear-gradient(90deg,#00c6ff,#0072ff);
        padding:18px;
        border-radius:14px;
        text-align:center;
        color:white;
        font-size:34px;
        font-weight:bold;
        margin-bottom:8px;
    }

    .subtitle {
        text-align:center;
        color:#cfcfcf;
        margin-bottom:20px;
        font-size:15px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# =====================================
# HEADER
# =====================================
st.markdown(
    """
    <div class='title-box'>🛡️ ANFC SELF HEALING</div>
    <div class='subtitle'>
    Adaptive Neural Fault Correction | Industrial Autonomous Reliability Platform
    </div>
    """,
    unsafe_allow_html=True
)

# =====================================
# API LOAD
# =====================================
try:
    response = requests.get(API_URL, timeout=5)
    data = response.json()
except:
    st.error("⚠️ API Offline. Run: python api.py")
    st.stop()

# =====================================
# LIVE STATUS
# =====================================
if data["future_risk"] == "HIGH":
    status = "🔴 HIGH RISK"
elif data["final_decision"] != "normal":
    status = "🟠 SELF HEALING ACTIVE"
else:
    status = "🟢 HEALTHY"

st.subheader(f"Live Status: {status}")

# =====================================
# KPI METRICS
# =====================================
c1, c2, c3, c4, c5 = st.columns(5)

c1.metric("CPU %", round(data["cpu"], 2))
c2.metric("Memory %", round(data["memory"], 2))
c3.metric("Disk %", round(data["disk"], 2))
c4.metric("Latency", data["latency"])
c5.metric("Confidence", f'{round(data["confidence"]*100,1)}%')

# =====================================
# RESOURCE CHART
# =====================================
st.subheader("📈 Live Resource Utilization")

chart_df = pd.DataFrame(
    {
        "Usage": [
            data["cpu"],
            data["memory"],
            data["disk"]
        ]
    },
    index=["CPU", "Memory", "Disk"]
)

st.bar_chart(chart_df)

# =====================================
# AI DECISION ENGINE
# =====================================
st.subheader("🧠 AI Decision Engine")

d1, d2, d3 = st.columns(3)

d1.info(f"Root Cause: {data['ml_root_cause']}")
d2.warning(f"Future Risk: {data['future_risk']}")
d3.success(f"Correction: {data['selected_fix']}")

# =====================================
# SELF HEALING ENGINE
# =====================================
st.subheader("🛠 Self Healing Engine")

h1, h2, h3 = st.columns(3)

h1.metric("Healed", str(data["healed"]))
h2.metric("CPU After", round(data["cpu_after"], 2))
h3.metric("Memory After", round(data["memory_after"], 2))

# =====================================
# ALERT CENTER
# =====================================
st.subheader("🚨 Alert Center")

if data["future_risk"] == "HIGH":
    st.error(f"Predicted Issue: {data['risk_reason']}")

elif data["final_decision"] != "normal":
    st.warning(f"Healing Triggered: {data['selected_fix']}")

else:
    st.success("System Stable. No active alerts.")

# =====================================
# LEARNING MEMORY
# =====================================
st.subheader("🧠 Learning Memory")

if os.path.exists("memory.json"):

    try:
        with open("memory.json", "r") as f:
            mem = json.load(f)

        rows = []

        for cause in mem:
            for action in mem[cause]:
                rows.append({
                    "Cause": cause,
                    "Action": action,
                    "Used": mem[cause][action]["used"],
                    "Success": mem[cause][action]["success"]
                })

        if rows:
            st.dataframe(
                pd.DataFrame(rows),
                use_container_width=True
            )
        else:
            st.info("No learning records yet.")

    except:
        st.warning("memory.json corrupted.")

else:
    st.info("memory.json not found.")

# =====================================
# INCIDENT AUDIT TRAIL (SAFE MODE)
# =====================================
st.subheader("📄 Incident Audit Trail")

if os.path.exists("incidents.csv"):

    try:
        df = pd.read_csv(
            "incidents.csv",
            on_bad_lines="skip",
            engine="python"
        )

        if not df.empty:
            st.dataframe(
                df.tail(15),
                use_container_width=True
            )
        else:
            st.info("Incident file exists but empty.")

    except Exception as e:
        st.warning("Incident file damaged. Safe mode enabled.")
        st.text(str(e))

else:
    st.info("No incidents recorded yet.")

# =====================================
# PLATFORM STATUS
# =====================================
st.subheader("⚙️ Platform Status")

st.write("Industrial Mode:", data["industrial_mode"])
st.write("Learning Memory:", data["learning_memory"])
st.write("Logs Feed:", data["logs"])

# =====================================
# FOOTER
# =====================================
st.caption(
    f"Last Refresh: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} | Auto Refresh Every 5 Seconds"
)