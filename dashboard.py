import streamlit as st
from pymongo import MongoClient
import pandas as pd
import time

# ================== PAGE CONFIG ==================
st.set_page_config(
    page_title="ICU Real-Time Monitoring",
    layout="wide"
)

# ================== SESSION STATE ==================
if "selected_room" not in st.session_state:
    st.session_state.selected_room = None

if "auto_refresh" not in st.session_state:
    st.session_state.auto_refresh = True

# ================== SIDEBAR ==================
st.sidebar.header("⚙️ Dashboard Control")

refresh_interval = st.sidebar.slider(
    "Refresh Interval (detik)",
    2, 30, 5
)

if st.sidebar.button("▶️ Start Auto Refresh"):
    st.session_state.auto_refresh = True

if st.sidebar.button("⏸ Stop Auto Refresh"):
    st.session_state.auto_refresh = False

st.sidebar.write(
    "Status:",
    "🟢 Aktif" if st.session_state.auto_refresh else "🔴 Mati"
)

# ================== TITLE ==================
st.title("🚑 ICU Real-Time System Monitoring")

# ================== MONGODB ==================
client = MongoClient("mongodb://localhost:27017/")
db = client["patient_db"]
collection = db["vitals"]

data = list(collection.find({}, {"_id": 0}))

if not data:
    st.error("❌ Data belum masuk ke MongoDB")
    st.stop()

df = pd.DataFrame(data)

# ================== DATA CLEANING ==================
df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")
df["heart_rate"] = pd.to_numeric(df["heart_rate"], errors="coerce")
df["temperature"] = pd.to_numeric(df["temperature"], errors="coerce")
df["spo2"] = pd.to_numeric(df["spo2"], errors="coerce")

df = df.dropna()
df = df.sort_values("timestamp")

# ================== STATUS FUNCTION ==================
def get_icu_status(row):
    if (
        row["heart_rate"] > 120 or row["heart_rate"] < 50
        or row["temperature"] > 38.5
        or row["spo2"] < 90
    ):
        return "Critical"
    elif (
        row["heart_rate"] > 100
        or row["temperature"] > 37.5
        or row["spo2"] < 95
    ):
        return "Warning"
    else:
        return "Normal"

# ================== LATEST DATA PER ROOM ==================
latest_per_room = (
    df.sort_values(["room_id", "timestamp"])
      .groupby("room_id")
      .tail(1)
      .sort_values("room_id")
      .reset_index(drop=True)
)

latest_per_room["status"] = latest_per_room.apply(get_icu_status, axis=1)

# ================== ICU ROOMS OVERVIEW ==================
st.subheader("🏥 ICU Rooms Overview")

cols = st.columns(4)

for idx, row in latest_per_room.iterrows():
    with cols[idx % 4]:
        status_icon = {
            "Normal": "🟢",
            "Warning": "🟡",
            "Critical": "🔴"
        }[row["status"]]

        st.markdown(f"### {row['room_id']}")
        st.markdown(f"**Status:** {status_icon} {row['status']}")
        st.markdown(f"❤️ HR: {row['heart_rate']} bpm")
        st.markdown(f"🌡️ Temp: {row['temperature']} °C")
        st.markdown(f"🫁 SpO2: {row['spo2']} %")

st.divider()

# ================== 📊 AGGREGATE ICU ANALYTICS ==================
st.subheader("📊 ICU Aggregate Analytics (All Rooms)")

agg_time = (
    df.groupby("timestamp")
      .agg({
          "heart_rate": "mean",
          "spo2": "mean",
          "temperature": "mean"
      })
      .reset_index()
)

c1, c2 = st.columns(2)

with c1:
    st.markdown("### ❤️ Avg Heart Rate & 🫁 Avg SpO2")
    st.line_chart(
        agg_time.set_index("timestamp")[["heart_rate", "spo2"]]
    )

with c2:
    st.markdown("### 🌡️ Avg Temperature")
    st.line_chart(
        agg_time.set_index("timestamp")[["temperature"]]
    )

st.markdown("### 🚨 ICU Room Status Distribution")

status_count = (
    latest_per_room["status"]
    .value_counts()
    .reset_index()
)
status_count.columns = ["status", "count"]

st.bar_chart(status_count.set_index("status"))

st.divider()

# ================== DETAIL PER ROOM ==================
st.markdown("## 📈 Detail Per ICU Room")

rooms = sorted(df["room_id"].unique())

if st.session_state.selected_room not in rooms:
    st.session_state.selected_room = rooms[0]

selected_room = st.selectbox(
    "Pilih ICU Room",
    rooms,
    key="selected_room"
)

room_df = df[df["room_id"] == selected_room]
latest = room_df.iloc[-1]

c1, c2, c3 = st.columns(3)
c1.metric("❤️ Heart Rate", f"{latest['heart_rate']} bpm")
c2.metric("🌡️ Temperature", f"{latest['temperature']} °C")
c3.metric("🫁 SpO2", f"{latest['spo2']} %")

st.markdown(f"### 📊 Vital Trends - {selected_room}")

st.line_chart(
    room_df.set_index("timestamp")[["heart_rate", "spo2"]]
)

st.line_chart(
    room_df.set_index("timestamp")[["temperature"]]
)

# ================== RAW DATA ==================
with st.expander("📄 Raw Data"):
    st.dataframe(room_df)

# ================== AUTO REFRESH EXECUTION ==================
if st.session_state.auto_refresh:
    time.sleep(refresh_interval)
    st.rerun()