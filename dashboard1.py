# import streamlit as st
# from pymongo import MongoClient
# import pandas as pd

# st.set_page_config(page_title="Patient Vitals Dashboard", layout="wide")
# st.title("📊 Patient Vitals Real-Time Dashboard")

# # ===== MongoDB Connection =====
# client = MongoClient("mongodb://localhost:27017/")
# db = client["patient_db"]
# collection = db["vitals"]   # ✅ SESUAI GAMBAR

# # ===== Load Data =====
# data = list(collection.find({}, {"_id": 0}))

# if not data:
#     st.error("❌ Data belum masuk ke MongoDB")
#     st.stop()

# df = pd.DataFrame(data)

# # ===== FIX TIMESTAMP =====
# df["timestamp"] = pd.to_datetime(df["timestamp"])
# df = df.sort_values("timestamp")

# # ===== METRICS =====
# latest = df.iloc[-1]

# col1, col2, col3 = st.columns(3)
# col1.metric("❤️ Heart Rate", f"{latest['heart_rate']} bpm")
# col2.metric("🌡️ Temperature", f"{latest['temperature']} °C")
# col3.metric("🫁 SpO2", f"{latest['spo2']} %")

# # ===== CHARTS =====
# st.subheader("📈 Vital Trends")

# st.line_chart(
#     df.set_index("timestamp")[["heart_rate", "spo2"]]
# )

# st.line_chart(
#     df.set_index("timestamp")[["temperature"]]
# )

# # ===== RAW DATA (OPSIONAL UAS) =====
# with st.expander("📄 Raw Data"):
#     st.dataframe(df)

# 2

# import streamlit as st
# from pymongo import MongoClient
# import pandas as pd

# # ================= CONFIG =================
# st.set_page_config(
#     page_title="ICU Monitoring Dashboard",
#     layout="wide"
# )

# # ================= STATE ROUTING =================
# if "page" not in st.session_state:
#     st.session_state.page = "overview"

# if "selected_room" not in st.session_state:
#     st.session_state.selected_room = None

# # ================= MONGODB =================
# client = MongoClient("mongodb://localhost:27017/")
# db = client["patient_db"]
# collection = db["vitals"]

# data = list(collection.find({}, {"_id": 0}))

# if not data:
#     st.error("❌ Data belum masuk ke MongoDB")
#     st.stop()

# df = pd.DataFrame(data)
# df["timestamp"] = pd.to_datetime(df["timestamp"])
# df = df.sort_values("timestamp")

# # ================= OVERVIEW PAGE =================
# if st.session_state.page == "overview":
#     st.title("🏥 ICU Monitoring Dashboard")

#     # ===== GLOBAL METRICS =====
#     col1, col2, col3, col4 = st.columns(4)

#     col1.metric("🏥 Total ICU Rooms", df["room_id"].nunique())
#     col2.metric("❤️ Avg Heart Rate", f"{df['heart_rate'].mean():.1f} bpm")
#     col3.metric("🌡️ Avg Temperature", f"{df['temperature'].mean():.1f} °C")
#     col4.metric("🫁 Avg SpO2", f"{df['spo2'].mean():.1f} %")

#     st.divider()

#     # ===== GLOBAL CHART =====
#     st.subheader("📈 Vital Trends (All Rooms)")
#     st.line_chart(
#         df.set_index("timestamp")[["heart_rate", "spo2", "temperature"]]
#     )

#     st.divider()

#     # ===== ROOM BUTTONS =====
#     st.subheader("🚑 ICU Rooms")

#     df["room_id"] = df["room_id"].astype(str)
#     df = df[df["room_id"] != "nan"]

#     rooms = sorted(df["room_id"].unique())
#     cols = st.columns(len(rooms))

#     for i, room in enumerate(rooms):
#         if cols[i].button(room):
#             st.session_state.page = "room"
#             st.session_state.selected_room = room
#             st.rerun()

# # ================= ROOM DETAIL PAGE =================
# elif st.session_state.page == "room":
#     room_id = st.session_state.selected_room
#     room_df = df[df["room_id"] == room_id]

#     st.title(f"🚑 Detail Monitoring {room_id}")

#     if st.button("⬅️ Kembali ke Dashboard"):
#         st.session_state.page = "overview"
#         st.rerun()

#     latest = room_df.iloc[-1]

#     col1, col2, col3 = st.columns(3)
#     col1.metric("❤️ Heart Rate", f"{latest['heart_rate']} bpm")
#     col2.metric("🌡️ Temperature", f"{latest['temperature']} °C")
#     col3.metric("🫁 SpO2", f"{latest['spo2']} %")

#     st.subheader("📈 Vital Trends")
#     st.line_chart(
#         room_df.set_index("timestamp")[["heart_rate", "spo2"]]
#     )

#     st.line_chart(
#         room_df.set_index("timestamp")[["temperature"]]
#     )

#     with st.expander("📄 Raw Data"):
#         st.dataframe(room_df)

# 3

# import streamlit as st
# from pymongo import MongoClient
# import pandas as pd
# from streamlit_autorefresh import st_autorefresh

# # ================== PAGE CONFIG (HARUS PALING ATAS) ==================
# st.set_page_config(
#     page_title="ICU Real-Time Monitoring",
#     layout="wide"
# )

# # ================== AUTO REFRESH ==================
# st_autorefresh(interval=5_000, key="icu_refresh")  # 5 detik

# st.title("🚑 ICU Real-Time System Monitoring")

# # ================== MONGODB ==================
# client = MongoClient("mongodb://localhost:27017/")
# db = client["patient_db"]
# collection = db["vitals"]

# data = list(collection.find({}, {"_id": 0}))

# if not data:
#     st.error("❌ Data belum masuk ke MongoDB")
#     st.stop()

# df = pd.DataFrame(data)

# # ================== DATA CLEANING (WAJIB) ==================
# df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")
# df["heart_rate"] = pd.to_numeric(df["heart_rate"], errors="coerce")
# df["temperature"] = pd.to_numeric(df["temperature"], errors="coerce")
# df["spo2"] = pd.to_numeric(df["spo2"], errors="coerce")

# df = df.dropna()
# df = df.sort_values("timestamp")

# # ================== STATUS FUNCTION ==================
# def get_icu_status(row):
#     if (
#         row["heart_rate"] > 120 or row["heart_rate"] < 50
#         or row["temperature"] > 38.5
#         or row["spo2"] < 90
#     ):
#         return "🔴 Critical"

#     elif (
#         row["heart_rate"] > 100
#         or row["temperature"] > 37.5
#         or row["spo2"] < 95
#     ):
#         return "🟡 Warning"

#     else:
#         return "🟢 Normal"

# # ================== LATEST DATA PER ROOM ==================
# latest_per_room = (
#     df.groupby("room_id", as_index=False)
#       .apply(lambda x: x.sort_values("timestamp").tail(1))
#       .reset_index(drop=True)
# )

# latest_per_room["status"] = latest_per_room.apply(get_icu_status, axis=1)

# # ================== DASHBOARD SUMMARY ==================
# st.subheader("📊 ICU Rooms Overview")

# cols = st.columns(4)

# for idx, row in latest_per_room.iterrows():
#     with cols[idx % 4]:
#         st.markdown(f"""
#         ### 🏥 {row['room_id']}
#         **Status:** {row['status']}  
#         ❤️ HR: {row['heart_rate']} bpm  
#         🌡️ Temp: {row['temperature']} °C  
#         🫁 SpO2: {row['spo2']} %
#         """)

# st.divider()

# # ================== ROOM SELECT ==================
# st.subheader("📈 Detail Per ICU Room")

# rooms = sorted(df["room_id"].astype(str).unique())
# selected_room = st.selectbox("Pilih ICU Room", rooms)

# room_df = df[df["room_id"].astype(str) == selected_room]

# # ================== METRICS ==================
# latest = room_df.iloc[-1]

# c1, c2, c3 = st.columns(3)
# c1.metric("❤️ Heart Rate", f"{latest['heart_rate']} bpm")
# c2.metric("🌡️ Temperature", f"{latest['temperature']} °C")
# c3.metric("🫁 SpO2", f"{latest['spo2']} %")

# # ================== CHARTS ==================
# st.subheader(f"📊 Vital Trends - {selected_room}")

# st.line_chart(
#     room_df.set_index("timestamp")[["heart_rate", "spo2"]]
# )

# st.line_chart(
#     room_df.set_index("timestamp")[["temperature"]]
# )

# # ================== RAW DATA ==================
# with st.expander("📄 Raw Data"):
#     st.dataframe(room_df)

# 4

# import streamlit as st
# from pymongo import MongoClient
# import pandas as pd
# from streamlit_autorefresh import st_autorefresh

# # ================== CONFIG ==================
# st.set_page_config(
#     page_title="ICU Big Data Dashboard",
#     layout="wide"
# )

# REFRESH_INTERVAL = 5  # detik

# # # ================== AUTO REFRESH ==================
# st_autorefresh(interval=5_000, key="icu_refresh")  # 5 detik

# # ================== TITLE ==================
# st.title("🚑 ICU Real-Time Big Data Dashboard")

# # ================== MONGODB ==================
# client = MongoClient("mongodb://localhost:27017/")
# db = client["patient_db"]
# collection = db["vitals"]

# data = list(collection.find({}, {"_id": 0}))

# if not data:
#     st.error("❌ Data belum masuk ke MongoDB")
#     st.stop()

# df = pd.DataFrame(data)

# # ================== DATA CLEANING ==================
# df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")
# df["heart_rate"] = pd.to_numeric(df["heart_rate"], errors="coerce")
# df["temperature"] = pd.to_numeric(df["temperature"], errors="coerce")
# df["spo2"] = pd.to_numeric(df["spo2"], errors="coerce")

# df = df.dropna()
# df = df.sort_values("timestamp")

# # ================== STATUS FUNCTION ==================
# def get_icu_status(row):
#     if (
#         row["heart_rate"] > 120 or row["heart_rate"] < 50
#         or row["temperature"] > 38.5
#         or row["spo2"] < 90
#     ):
#         return "Critical"
#     elif (
#         row["heart_rate"] > 100
#         or row["temperature"] > 37.5
#         or row["spo2"] < 95
#     ):
#         return "Warning"
#     else:
#         return "Normal"

# # ================== LATEST DATA PER ROOM ==================
# latest_per_room = (
#     df.groupby("room_id")
#       .tail(1)
#       .reset_index(drop=True)
# )

# latest_per_room["status"] = latest_per_room.apply(get_icu_status, axis=1)

# # ================== ICU ROOMS OVERVIEW ==================
# st.subheader("🏥 ICU Rooms Overview")

# cols = st.columns(4)

# for idx, row in latest_per_room.iterrows():
#     with cols[idx % 4]:
#         status_color = {
#             "Normal": "🟢",
#             "Warning": "🟡",
#             "Critical": "🔴"
#         }[row["status"]]

#         st.markdown(f"""
#         ### {row['room_id']}
#         **Status:** {status_color} {row['status']}  
#         ❤️ HR: {row['heart_rate']} bpm  
#         🌡️ Temp: {row['temperature']} °C  
#         🫁 SpO2: {row['spo2']} %
#         """)

# st.divider()

# # ================== 📊 AGGREGATE ICU CHARTS ==================
# st.subheader("📊 ICU Aggregate Analytics (All Rooms)")

# # ---- AGGREGATE PER TIME ----
# agg_time = (
#     df.groupby("timestamp")
#       .agg({
#           "heart_rate": "mean",
#           "spo2": "mean",
#           "temperature": "mean"
#       })
#       .reset_index()
# )

# c1, c2 = st.columns(2)

# with c1:
#     st.markdown("### ❤️ Avg Heart Rate & 🫁 Avg SpO2")
#     st.line_chart(
#         agg_time.set_index("timestamp")[["heart_rate", "spo2"]]
#     )

# with c2:
#     st.markdown("### 🌡️ Avg Temperature")
#     st.line_chart(
#         agg_time.set_index("timestamp")[["temperature"]]
#     )

# # ---- STATUS DISTRIBUTION ----
# st.markdown("### 🚨 ICU Room Status Distribution")

# status_count = (
#     latest_per_room["status"]
#     .value_counts()
#     .reset_index()
# )
# status_count.columns = ["status", "count"]

# st.bar_chart(
#     status_count.set_index("status")
# )

# st.divider()

# # ================== DETAIL PER ROOM ==================
# st.subheader("📈 Detail Per ICU Room")

# rooms = sorted(df["room_id"].unique())
# selected_room = st.selectbox("Pilih ICU Room", rooms)

# room_df = df[df["room_id"] == selected_room]

# latest = room_df.iloc[-1]

# c1, c2, c3 = st.columns(3)
# c1.metric("❤️ Heart Rate", f"{latest['heart_rate']} bpm")
# c2.metric("🌡️ Temperature", f"{latest['temperature']} °C")
# c3.metric("🫁 SpO2", f"{latest['spo2']} %")

# st.markdown(f"### 📊 Vital Trends - {selected_room}")

# st.line_chart(
#     room_df.set_index("timestamp")[["heart_rate", "spo2"]]
# )

# st.line_chart(
#     room_df.set_index("timestamp")[["temperature"]]
# )

# # ================== RAW DATA ==================
# with st.expander("📄 Raw Data"):
#     st.dataframe(room_df)

# update5

# import streamlit as st
# from pymongo import MongoClient
# import pandas as pd
# from streamlit_autorefresh import st_autorefresh

# # ================== PAGE CONFIG ==================
# st.set_page_config(
#     page_title="ICU Big Data Dashboard",
#     layout="wide"
# )

# # ================== AUTO REFRESH ==================
# st_autorefresh(interval=5_000, key="icu_refresh")  # 5 detik

# # ================== SESSION STATE ==================
# if "selected_room" not in st.session_state:
#     st.session_state.selected_room = None

# # ================== TITLE ==================
# st.title("🚑 ICU Real-Time Big Data Dashboard")

# # ================== MONGODB ==================
# client = MongoClient("mongodb://localhost:27017/")
# db = client["patient_db"]
# collection = db["vitals"]

# data = list(collection.find({}, {"_id": 0}))

# if not data:
#     st.error("❌ Data belum masuk ke MongoDB")
#     st.stop()

# df = pd.DataFrame(data)

# # ================== DATA CLEANING ==================
# df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")
# df["heart_rate"] = pd.to_numeric(df["heart_rate"], errors="coerce")
# df["temperature"] = pd.to_numeric(df["temperature"], errors="coerce")
# df["spo2"] = pd.to_numeric(df["spo2"], errors="coerce")

# df = df.dropna()
# df = df.sort_values("timestamp")

# # ================== STATUS FUNCTION ==================
# def get_icu_status(row):
#     if (
#         row["heart_rate"] > 120 or row["heart_rate"] < 50
#         or row["temperature"] > 38.5
#         or row["spo2"] < 90
#     ):
#         return "Critical"
#     elif (
#         row["heart_rate"] > 100
#         or row["temperature"] > 37.5
#         or row["spo2"] < 95
#     ):
#         return "Warning"
#     else:
#         return "Normal"

# # ================== LATEST DATA PER ROOM (FIXED ORDER) ==================
# latest_per_room = (
#     df.sort_values(["room_id", "timestamp"])
#       .groupby("room_id")
#       .tail(1)
#       .sort_values("room_id")   # 🔒 posisi terkunci
#       .reset_index(drop=True)
# )

# latest_per_room["status"] = latest_per_room.apply(get_icu_status, axis=1)

# # ================== ICU ROOMS OVERVIEW ==================
# st.subheader("🏥 ICU Rooms Overview")

# cols = st.columns(4)

# for idx, row in latest_per_room.iterrows():
#     with cols[idx % 4]:

#         status_icon = {
#             "Normal": "🟢",
#             "Warning": "🟡",
#             "Critical": "🔴"
#         }[row["status"]]

#         st.markdown(f"### {row['room_id']}")
#         st.markdown(f"**Status:** {status_icon} {row['status']}")
#         st.markdown(f"❤️ HR: {row['heart_rate']} bpm")
#         st.markdown(f"🌡️ Temp: {row['temperature']} °C")
#         st.markdown(f"🫁 SpO2: {row['spo2']} %")

#         if st.button(f"🔍 View {row['room_id']}", key=f"btn_{row['room_id']}"):
#             st.session_state.selected_room = row["room_id"]

# st.divider()

# # ================== 📊 AGGREGATE ICU ANALYTICS ==================
# st.subheader("📊 ICU Aggregate Analytics (All Rooms)")

# agg_time = (
#     df.groupby("timestamp")
#       .agg({
#           "heart_rate": "mean",
#           "spo2": "mean",
#           "temperature": "mean"
#       })
#       .reset_index()
# )

# c1, c2 = st.columns(2)

# with c1:
#     st.markdown("### ❤️ Avg Heart Rate & 🫁 Avg SpO2")
#     st.line_chart(
#         agg_time.set_index("timestamp")[["heart_rate", "spo2"]]
#     )

# with c2:
#     st.markdown("### 🌡️ Avg Temperature")
#     st.line_chart(
#         agg_time.set_index("timestamp")[["temperature"]]
#     )

# st.markdown("### 🚨 ICU Room Status Distribution")

# status_count = (
#     latest_per_room["status"]
#     .value_counts()
#     .reset_index()
# )
# status_count.columns = ["status", "count"]

# st.bar_chart(status_count.set_index("status"))

# st.divider()

# # ================== DETAIL PER ROOM ==================
# st.markdown("## 📈 Detail Per ICU Room")

# rooms = sorted(df["room_id"].unique())

# # 🔒 fallback aman
# if st.session_state.selected_room not in rooms:
#     st.session_state.selected_room = rooms[0]

# selected_room = st.selectbox(
#     "Pilih ICU Room",
#     rooms,
#     key="selected_room"
# )

# room_df = df[df["room_id"] == selected_room]

# latest = room_df.iloc[-1]

# c1, c2, c3 = st.columns(3)
# c1.metric("❤️ Heart Rate", f"{latest['heart_rate']} bpm")
# c2.metric("🌡️ Temperature", f"{latest['temperature']} °C")
# c3.metric("🫁 SpO2", f"{latest['spo2']} %")

# st.markdown(f"### 📊 Vital Trends - {selected_room}")

# st.line_chart(
#     room_df.set_index("timestamp")[["heart_rate", "spo2"]]
# )

# st.line_chart(
#     room_df.set_index("timestamp")[["temperature"]]
# )

# # ================== RAW DATA ==================
# with st.expander("📄 Raw Data"):
#     st.dataframe(room_df)

# 7

# import streamlit as st
# from pymongo import MongoClient
# import pandas as pd
# import time

# # ================== PAGE CONFIG ==================
# st.set_page_config(
#     page_title="ICU Big Data Dashboard",
#     layout="wide"
# )

# st.title("🚑 ICU Real-Time Big Data Dashboard")

# # ================== AUTO REFRESH STATE ==================
# if "auto_refresh" not in st.session_state:
#     st.session_state.auto_refresh = False

# # ================== SIDEBAR CONTROL ==================
# st.sidebar.header("⚙️ Dashboard Control")

# refresh_interval = st.sidebar.slider(
#     "Refresh Interval (detik)",
#     min_value=2,
#     max_value=30,
#     value=5
# )

# if st.sidebar.button("▶️ Start Auto Refresh"):
#     st.session_state.auto_refresh = True

# if st.sidebar.button("⏸ Stop Auto Refresh"):
#     st.session_state.auto_refresh = False

# st.sidebar.write(
#     "Status:",
#     "🟢 Aktif" if st.session_state.auto_refresh else "🔴 Mati"
# )

# # ================== MONGODB ==================
# client = MongoClient("mongodb://localhost:27017/")
# db = client["patient_db"]
# collection = db["vitals"]

# data = list(collection.find({}, {"_id": 0}))

# if not data:
#     st.error("❌ Data belum masuk ke MongoDB")
#     st.stop()

# df = pd.DataFrame(data)

# # ================== DATA CLEANING ==================
# df["timestamp"] = pd.to_datetime(df["timestamp"])
# df["heart_rate"] = pd.to_numeric(df["heart_rate"])
# df["temperature"] = pd.to_numeric(df["temperature"])
# df["spo2"] = pd.to_numeric(df["spo2"])
# df = df.sort_values("timestamp")

# # ================== STATUS FUNCTION ==================
# def get_icu_status(row):
#     if (
#         row["heart_rate"] > 120 or row["heart_rate"] < 50
#         or row["temperature"] > 38.5
#         or row["spo2"] < 90
#     ):
#         return "🔴 Critical"
#     elif (
#         row["heart_rate"] > 100
#         or row["temperature"] > 37.5
#         or row["spo2"] < 95
#     ):
#         return "🟡 Warning"
#     else:
#         return "🟢 Normal"

# # ================== LATEST DATA PER ROOM ==================
# latest_per_room = (
#     df.groupby("room_id")
#       .tail(1)
#       .reset_index(drop=True)
# )

# latest_per_room["status"] = latest_per_room.apply(get_icu_status, axis=1)

# # ================== ICU OVERVIEW ==================
# st.subheader("📊 ICU Rooms Overview")

# cols = st.columns(4)
# for idx, row in latest_per_room.iterrows():
#     with cols[idx % 4]:
#         st.markdown(f"""
#         ### 🏥 {row['room_id']}
#         **Status:** {row['status']}  
#         ❤️ HR: {row['heart_rate']} bpm  
#         🌡️ Temp: {row['temperature']} °C  
#         🫁 SpO2: {row['spo2']} %
#         """)

# st.divider()

# # ================== ROOM DETAIL ==================
# st.subheader("📈 Detail Per ICU Room")

# rooms = sorted(df["room_id"].dropna().unique())
# selected_room = st.selectbox("Pilih ICU Room", rooms)

# room_df = df[df["room_id"] == selected_room]

# latest = room_df.iloc[-1]

# c1, c2, c3 = st.columns(3)
# c1.metric("❤️ Heart Rate", f"{latest['heart_rate']} bpm")
# c2.metric("🌡️ Temperature", f"{latest['temperature']} °C")
# c3.metric("🫁 SpO2", f"{latest['spo2']} %")

# # ================== ROOM CHART ==================
# st.subheader(f"📊 Vital Trends - {selected_room}")

# st.line_chart(
#     room_df.set_index("timestamp")[["heart_rate", "spo2"]]
# )

# st.line_chart(
#     room_df.set_index("timestamp")[["temperature"]]
# )

# # ================== AGGREGATE CHART (SEMUA RUANGAN) ==================
# st.subheader("📉 ICU Aggregate Trends (All Rooms)")

# agg_df = (
#     df.groupby("timestamp")
#       .mean(numeric_only=True)
#       .reset_index()
#       .set_index("timestamp")
# )

# st.line_chart(
#     agg_df[["heart_rate", "spo2", "temperature"]]
# )

# # ================== RAW DATA ==================
# with st.expander("📄 Raw Data"):
#     st.dataframe(df)

# # ================== AUTO REFRESH EXECUTION ==================
# if st.session_state.auto_refresh:
#     time.sleep(refresh_interval)
#     st.rerun()


# update8

import streamlit as st
from pymongo import MongoClient
import pandas as pd
import time

# ================== PAGE CONFIG ==================
st.set_page_config(
    page_title="ICU Big Data Dashboard",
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
st.title("🚑 ICU Real-Time Big Data Dashboard")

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