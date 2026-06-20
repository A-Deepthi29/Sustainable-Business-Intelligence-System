# import streamlit as st
# import pandas as pd
# import numpy as np
# import time
# from sklearn.linear_model import LinearRegression
# from sklearn.metrics import mean_absolute_error
# from supabase import create_client

# # ==========================================
# # PAGE CONFIG
# # ==========================================
# st.set_page_config(
#     page_title="Sustainable BI System",
#     layout="wide",
#     page_icon="🌱"
# )

# # ==========================================
# # SUPABASE CONNECTION
# # ==========================================
# SUPABASE_URL = st.secrets["SUPABASE_URL"]
# SUPABASE_KEY = st.secrets["SUPABASE_KEY"]

# supabase = create_client(
#     SUPABASE_URL,
#     SUPABASE_KEY
# )

# # ==========================================
# # PAGE HEADER
# # ==========================================
# st.title("🌱 Sustainable Business Intelligence System")
# st.subheader("How to Measure & Validate Your Sustainability Results")

# # ==========================================
# # CLOUD DATA COLLECTION
# # ==========================================
# st.write("## 🌍 Shared Cloud Database Demo")

# with st.form("user_form"):

#     user_name = st.text_input("Name")
#     user_email = st.text_input("Email")

#     submit = st.form_submit_button("Save to Cloud")

#     if submit:

#         if user_name and user_email:

#             try:

#                 supabase.table("users").insert({
#                     "name": user_name,
#                     "email": user_email
#                 }).execute()

#                 st.success("✅ Data stored in Supabase Cloud")

#             except Exception as e:

#                 st.error(f"Database Error: {e}")

#         else:

#             st.warning("Please enter both name and email.")

# if st.button("View Shared Data"):

#     try:

#         result = supabase.table("users").select("*").execute()

#         st.dataframe(
#             pd.DataFrame(result.data),
#             use_container_width=True
#         )

#     except Exception as e:

#         st.error(f"Error loading data: {e}")

# st.divider()

# # ==========================================
# # SIDEBAR CONTROLS
# # ==========================================
# st.sidebar.header("🔬 Run Your Experiments Here")
# st.sidebar.write("Flip these switches to see the difference in results!")

# eco_mode = st.sidebar.toggle(
#     "Activate Eco-Mode (Lightweight Model)",
#     value=True
# )

# privacy_protection = st.sidebar.toggle(
#     "Enforce Privacy-by-Design",
#     value=True
# )

# # ==========================================
# # MOCK ENTERPRISE DATA GENERATION
# # ==========================================
# @st.cache_data
# def load_raw_data():

#     np.random.seed(42)

#     dates = pd.date_range(
#         start="2026-06-01",
#         periods=14
#     )

#     data = {
#         "Date": np.repeat(dates, 3),
#         "Customer_Name": [f"Customer_{i}" for i in range(42)],
#         "Customer_Email": [f"user{i}@email.com" for i in range(42)],
#         "Age_Group": np.random.choice(
#             ["Youth", "Senior"],
#             size=42,
#             p=[0.7, 0.3]
#         ),
#         "Cups_Bought": np.random.randint(
#             1,
#             10,
#             size=42
#         ),
#         "Temperature_C": np.repeat(
#             np.random.randint(28, 40, size=14),
#             3
#         )
#     }

#     return pd.DataFrame(data)

# raw_df = load_raw_data()

# # ==========================================
# # PRIVACY VALIDATION
# # ==========================================
# st.write("## 1. Privacy Validation Results")

# col_priv1, col_priv2 = st.columns(2)

# if privacy_protection:

#     processed_df = raw_df.drop(
#         columns=[
#             "Customer_Name",
#             "Customer_Email"
#         ]
#     )

#     bi_data = processed_df.groupby(
#         ["Date", "Age_Group"]
#     ).agg({
#         "Cups_Bought": "sum",
#         "Temperature_C": "mean"
#     }).reset_index()

#     with col_priv1:
#         st.success("🔒 Privacy-by-Design: ACTIVE")

#         st.metric(
#             label="Personal Records Leaked to AI",
#             value="0 Records"
#         )

#     with col_priv2:
#         st.info(
#             "Names and emails are removed before analysis."
#         )

# else:

#     bi_data = raw_df.copy()

#     with col_priv1:

#         st.error("🚨 Privacy-by-Design: DISABLED")

#         st.metric(
#             label="Personal Records Leaked to AI",
#             value=f"{len(raw_df)} Records"
#         )

#     with col_priv2:

#         st.warning(
#             "Sensitive personal identifiers are exposed."
#         )

# st.dataframe(
#     bi_data.head(),
#     use_container_width=True
# )

# st.divider()

# # ==========================================
# # POWER & COMPUTE EFFICIENCY
# # ==========================================
# st.write("## 2. Power & Compute Efficiency Results")

# X = bi_data[["Temperature_C"]]
# y = bi_data["Cups_Bought"]

# model = LinearRegression()
# model.fit(X, y)

# start_time = time.perf_counter()

# if eco_mode:

#     predictions = model.predict(X)

#     simulated_carbon = 0.002

# else:

#     predictions = model.predict(X)

#     for _ in range(2000000):
#         _ = 999 * 999

#     simulated_carbon = 0.085

# end_time = time.perf_counter()

# compute_time = end_time - start_time

# col_p1, col_p2 = st.columns(2)

# with col_p1:

#     st.metric(
#         "Algorithmic Processing Time",
#         f"{compute_time:.4f} seconds"
#     )

# with col_p2:

#     st.metric(
#         "Simulated Cloud Carbon Footprint",
#         f"{simulated_carbon} g CO2e",
#         delta="-97%" if eco_mode else "+4150%"
#     )

# st.divider()

# # ==========================================
# # FAIRNESS ANALYSIS
# # ==========================================
# st.write("## 3. Algorithmic Bias & Fairness Results")

# bi_data["Predicted_Sales"] = predictions

# youth_preds = bi_data[
#     bi_data["Age_Group"] == "Youth"
# ]["Predicted_Sales"].mean()

# senior_preds = bi_data[
#     bi_data["Age_Group"] == "Senior"
# ]["Predicted_Sales"].mean()

# fairness_ratio = min(
#     youth_preds,
#     senior_preds
# ) / max(
#     youth_preds,
#     senior_preds
# )

# col_b1, col_b2 = st.columns(2)

# with col_b1:

#     st.metric(
#         "Model Fairness Score",
#         f"{fairness_ratio:.2f}"
#     )

# with col_b2:

#     if fairness_ratio >= 0.80:

#         st.success(
#             "⚖️ Fairness Test PASSED"
#         )

#     else:

#         st.error(
#             "🚨 Fairness Test FAILED"
#         )

# mae = mean_absolute_error(
#     y,
#     bi_data["Predicted_Sales"]
# )

# st.info(
#     f"📋 Accuracy Audit Check: MAE = {mae:.2f}"
# )

# st.divider()

# st.success(
#     "✅ Sustainable BI Dashboard Running Successfully"
# )
# ==========================================
# SIDEBAR NAVIGATION
# ==========================================
import streamlit as st

# ==========================================
# PAGE CONFIG
# ==========================================
st.set_page_config(
    page_title="Sustainable BI System",
    page_icon="🌱",
    layout="wide"
)

# ==========================================
# HEADER
# ==========================================
st.title("🌱 Sustainable Business Intelligence System")

st.markdown("""
### Welcome to the Sustainable BI Dashboard

This system demonstrates how modern Business Intelligence can be:

- 🔒 Privacy Aware
- ⚡ Energy Efficient
- ⚖️ Fair and Responsible
- ☁️ Cloud Connected

Use the navigation menu on the left to explore each module.
""")

# ==========================================
# DASHBOARD OVERVIEW
# ==========================================

col1, col2 = st.columns(2)

with col1:
    st.info("""
    🌍 **Cloud Database**

    Store and retrieve user data using Supabase Cloud.
    """)

    st.success("""
    🔒 **Privacy Validation**

    Validate Privacy-by-Design principles.
    """)

with col2:
    st.warning("""
    ⚡ **Power & Efficiency**

    Compare Eco Mode and Normal Mode.
    """)

    st.error("""
    ⚖️ **Fairness Analysis**

    Evaluate model bias and fairness.
    """)

# ==========================================
# PROJECT WORKFLOW
# ==========================================

st.subheader("📊 System Workflow")

st.code("""
Data Collection
      ↓
Privacy Validation
      ↓
Machine Learning Analysis
      ↓
Power & Carbon Evaluation
      ↓
Fairness Assessment
      ↓
Sustainability Report
""")