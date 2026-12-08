import streamlit as st
import pandas as pd
import time
from datetime import datetime
import os

ts = time.time()
date = datetime.fromtimestamp(ts).strftime("%d-%m-%Y")
timestamp = datetime.fromtimestamp(ts).strftime("%H:%M-%S")

file_path = f"Attendance/Attendance_{date}.csv"

if os.path.exists(file_path):
    df = pd.read_csv(file_path)
    st.dataframe(df.style.highlight_max(axis=0))
else:
    st.warning(f"No attendance file found for {date}.")
#streamlit run app.py