import streamlit as st
import sqlite3
import pandas as pd
from datetime import date

conn = sqlite3.connect("inventory.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS licenses(
id INTEGER PRIMARY KEY AUTOINCREMENT,
software TEXT,
license_key TEXT,
expiry DATE
)
""")
conn.commit()

st.title("💾 IT Inventory & License Management")

menu = st.sidebar.selectbox("Menu", ["Add License", "View Licenses"])

if menu == "Add License":
    software = st.text_input("Software Name")
    key = st.text_input("License Key")
    expiry = st.date_input("Expiry Date")

    if st.button("Add"):
        cursor.execute("""
            INSERT INTO licenses(software,license_key,expiry)
            VALUES(?,?,?)
        """, (software, key, expiry))
        conn.commit()
        st.success("License Added!")

elif menu == "View Licenses":
    df = pd.read_sql_query("SELECT * FROM licenses", conn)
    st.dataframe(df)

    today = date.today()
    for index, row in df.iterrows():
        if pd.to_datetime(row["expiry"]).date() < today:
            st.error(f"⚠ {row['software']} License Expired!")
