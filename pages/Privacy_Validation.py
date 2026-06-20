import streamlit as st
import pandas as pd
import numpy as np

# ==========================================
# PAGE CONFIG
# ==========================================
st.set_page_config(
    page_title="Privacy Validation",
    page_icon="🔒",
    layout="wide"
)

# ==========================================
# PAGE HEADER
# ==========================================
st.title("🔒 Privacy Validation")
st.subheader("Privacy-by-Design Verification")

# ==========================================
# PRIVACY TOGGLE
# ==========================================
privacy_protection = st.toggle(
    "Enable Privacy Protection",
    value=True
)

# ==========================================
# MOCK DATA GENERATION
# ==========================================
@st.cache_data
def load_raw_data():

    np.random.seed(42)

    dates = pd.date_range(
        start="2026-06-01",
        periods=14
    )

    data = {
        "Date": np.repeat(dates, 3),
        "Customer_Name": [f"Customer_{i}" for i in range(42)],
        "Customer_Email": [f"user{i}@email.com" for i in range(42)],
        "Age_Group": np.random.choice(
            ["Youth", "Senior"],
            size=42,
            p=[0.7, 0.3]
        ),
        "Cups_Bought": np.random.randint(
            1,
            10,
            size=42
        ),
        "Temperature_C": np.repeat(
            np.random.randint(28, 40, size=14),
            3
        )
    }

    return pd.DataFrame(data)

raw_df = load_raw_data()

# ==========================================
# PRIVACY VALIDATION
# ==========================================
if privacy_protection:

    processed_df = raw_df.drop(
        columns=[
            "Customer_Name",
            "Customer_Email"
        ]
    )

    leaked_records = 0

    privacy_status = "ACTIVE"

else:

    processed_df = raw_df.copy()

    leaked_records = len(raw_df)

    privacy_status = "DISABLED"

# ==========================================
# PRIVACY METRICS
# ==========================================
st.markdown("## 📊 Privacy Metrics")

col1, col2 = st.columns(2)

with col1:

    if privacy_protection:

        st.success(
            "🔒 Privacy-by-Design: ACTIVE"
        )

    else:

        st.error(
            "🚨 Privacy-by-Design: DISABLED"
        )

with col2:

    st.metric(
        "Personal Records Exposed",
        leaked_records
    )

# ==========================================
# DATA COMPARISON
# ==========================================
st.divider()

col3, col4 = st.columns(2)

with col3:

    st.markdown("### 🗂 Original Dataset")

    st.dataframe(
        raw_df.head(),
        use_container_width=True
    )

with col4:

    st.markdown("### 🔐 Protected Dataset")

    st.dataframe(
        processed_df.head(),
        use_container_width=True
    )

# ==========================================
# PRIVACY AUDIT
# ==========================================
st.divider()

st.markdown("## 📝 Privacy Audit Report")

if privacy_protection:

    st.success("""
    Privacy Check Passed

    ✓ Customer Names Removed

    ✓ Customer Emails Removed

    ✓ Data Aggregation Possible

    ✓ Privacy-by-Design Implemented
    """)

else:

    st.error("""
    Privacy Check Failed

    ✗ Customer Names Visible

    ✗ Customer Emails Visible

    ✗ Personal Data Exposure Risk
    """)

# ==========================================
# DATASET SUMMARY
# ==========================================
st.divider()

st.markdown("## 📈 Dataset Summary")

col5, col6, col7 = st.columns(3)

with col5:

    st.metric(
        "Total Records",
        len(raw_df)
    )

with col6:

    st.metric(
        "Protected Records",
        len(processed_df)
    )

with col7:

    st.metric(
        "Privacy Status",
        privacy_status
    )

# ==========================================
# FOOTER
# ==========================================
st.divider()

st.success(
    "🔒 Privacy Validation Module Running Successfully"
)