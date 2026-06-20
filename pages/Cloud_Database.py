import streamlit as st
import pandas as pd
from supabase import create_client

# ==========================================
# PAGE CONFIG
# ==========================================
st.set_page_config(
    page_title="Cloud Database",
    page_icon="🌍",
    layout="wide"
)

# ==========================================
# SUPABASE CONNECTION
# ==========================================
SUPABASE_URL = st.secrets["SUPABASE_URL"]
SUPABASE_KEY = st.secrets["SUPABASE_KEY"]

supabase = create_client(
    SUPABASE_URL,
    SUPABASE_KEY
)

# ==========================================
# PAGE HEADER
# ==========================================
st.title("🌍 Cloud Database")
st.subheader("Store and Retrieve Data from Supabase Cloud")

st.divider()

# ==========================================
# ADD USER SECTION
# ==========================================
st.markdown("## ➕ Add New User")

with st.form("user_form"):

    user_name = st.text_input("Name")

    user_email = st.text_input("Email")

    submit = st.form_submit_button(
        "💾 Save to Cloud"
    )

    if submit:

        if user_name and user_email:

            try:

                supabase.table("users").insert({
                    "name": user_name,
                    "email": user_email
                }).execute()

                st.success(
                    "✅ User data successfully stored in Supabase Cloud"
                )

            except Exception as e:

                st.error(
                    f"Database Error: {e}"
                )

        else:

            st.warning(
                "⚠️ Please enter both Name and Email."
            )

st.divider()

# ==========================================
# VIEW DATA SECTION
# ==========================================
st.markdown("## 📋 View Shared Cloud Data")

if st.button("🔄 Load Users"):

    try:

        result = supabase.table(
            "users"
        ).select("*").execute()

        df = pd.DataFrame(result.data)

        if len(df) > 0:

            st.success(
                f"✅ {len(df)} Records Retrieved"
            )

            st.dataframe(
                df,
                use_container_width=True
            )

        else:

            st.info(
                "No records found."
            )

    except Exception as e:

        st.error(
            f"Error loading data: {e}"
        )

st.divider()

# ==========================================
# CLOUD METRICS
# ==========================================
st.markdown("## ☁️ Cloud Statistics")

col1, col2, col3 = st.columns(3)

try:

    result = supabase.table(
        "users"
    ).select("*").execute()

    total_users = len(result.data)

except:

    total_users = 0

with col1:

    st.metric(
        "Total Users",
        total_users
    )

with col2:

    st.metric(
        "Database",
        "Supabase"
    )

with col3:

    st.metric(
        "Storage Mode",
        "Cloud"
    )

st.divider()

st.success(
    "🌍 Cloud Database Module Running Successfully"
)