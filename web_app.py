import sys
from pathlib import Path
import streamlit as st

PROJECT_DIR = Path(__file__).parent
sys.path.insert(0, str(PROJECT_DIR))

from app_model.db import connect_database
from app_model.records import count_records, get_all_records, search_records
from app_model.schema import create_user_table
from app_model.users import login_user, register_user

st.set_page_config(page_title="CST1510 App", layout="wide")
st.title("CST1510 — Browser App")

conn = connect_database()
create_user_table(conn)

tab1, tab2, tab3 = st.tabs(["Login / Register", "Records Viewer", "Search"])

with tab1:
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Login")
        l_user = st.text_input("Username", key="login_u")
        l_pass = st.text_input("Password", type="password", key="login_p")
        if st.button("Log In"):
            ok, msg = login_user(conn, l_user, l_pass)
            if ok:
                st.success(f"Logged in: {msg}")
            else:
                st.error(f"Failed: {msg}")

    with col2:
        st.subheader("Register")
        r_user = st.text_input("New Username", key="reg_u")
        r_pass = st.text_input("New Password (min 8 chars)", type="password", key="reg_p")
        if st.button("Create Account"):
            ok, msg = register_user(conn, r_user, r_pass)
            if ok:
                st.success(f"Registered: {msg}")
            else:
                st.error(f"Failed: {msg}")

with tab2:
    st.subheader(f"Total Records in Database: {count_records(conn)}")
    df_all = get_all_records(conn)
    st.dataframe(df_all, use_container_width=True)

with tab3:
    st.subheader("Search Records")
    df_sample = get_all_records(conn)
    cols = [c for c in df_sample.columns if c != "row_id"]
    selected_col = st.selectbox("Select column", cols)
    query_text = st.text_input("Search value")
    if st.button("Search"):
        try:
            res = search_records(conn, selected_col, query_text)
            st.write(f"Found {len(res)} matching row(s):")
            st.dataframe(res, use_container_width=True)
        except Exception as e:
            st.error(str(e))

conn.close()