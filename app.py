# streamlit_2026_calendar.py
import streamlit as st
import calendar
from datetime import datetime
from PIL import Image

# --- Page config ---
st.set_page_config(page_title="2026 Calendar", layout="wide")

# --- Title ---
st.title("📅 2026 Calendar")

# --- Sidebar to select month ---
month_number = st.sidebar.selectbox(
    "Select Month", 
    list(range(1, 13)), 
    format_func=lambda x: calendar.month_name[x]
)

# --- Display Month Calendar ---
year = 2026
month_calendar = calendar.month(year, month_number)
st.text(f"🗓 {calendar.month_name[month_number]} {year}")
st.text(month_calendar)

# --- Add your image and name at the bottom ---
st.markdown("---")
st.markdown("### 👤 My Info")
try:
    # Replace 'my_photo.jpg' with your image path
    image = Image.open("my_photo.jpg")
    st.image(image, width=200)  # You can adjust the size
except:
    st.warning("my_pic.jpg")

st.markdown("**Azeezullah Noohpoto**")
