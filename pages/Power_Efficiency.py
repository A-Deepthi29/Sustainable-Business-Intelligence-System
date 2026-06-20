import streamlit as st
import pandas as pd
import numpy as np
import time
from sklearn.linear_model import LinearRegression

# ==========================================
# PAGE CONFIG
# ==========================================
st.set_page_config(
    page_title="Power & Efficiency",
    page_icon="⚡",
    layout="wide"
)

# ==========================================
# PAGE HEADER
# ==========================================
st.title("⚡ Power & Compute Efficiency")
st.subheader("Green Computing & Sustainability Analysis")

# ==========================================
# ECO MODE TOGGLE
# ==========================================
eco_mode = st.toggle(
    "Activate Eco Mode",
    value=True
)

# ==========================================
# GENERATE SAMPLE DATA
# ==========================================
@st.cache_data
def load_data():

    np.random.seed(42)

    dates = pd.date_range(
        start="2026-06-01",
        periods=14
    )

    data = {
        "Date": np.repeat(dates, 3),
        "Age_Group": np.random.choice(
            ["Youth", "Senior"],
            size=42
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

df = load_data()

# ==========================================
# MODEL TRAINING
# ==========================================
X = df[["Temperature_C"]]
y = df["Cups_Bought"]

model = LinearRegression()
model.fit(X, y)

# ==========================================
# COMPUTE TEST
# ==========================================
start_time = time.perf_counter()

predictions = model.predict(X)

if eco_mode:

    simulated_carbon = 0.002

else:

    for _ in range(2000000):
        _ = 999 * 999

    simulated_carbon = 0.085

end_time = time.perf_counter()

compute_time = end_time - start_time

# ==========================================
# EFFICIENCY METRICS
# ==========================================
st.markdown("## 📊 Efficiency Metrics")

col1, col2 = st.columns(2)

with col1:

    st.metric(
        "Processing Time",
        f"{compute_time:.4f} sec"
    )

with col2:

    st.metric(
        "Carbon Footprint",
        f"{simulated_carbon} g CO₂e",
        delta="-97%" if eco_mode else "+4150%"
    )

# ==========================================
# ECO MODE STATUS
# ==========================================
st.divider()

st.markdown("## ♻️ Sustainability Status")

if eco_mode:

    st.success("""
    Eco Mode Enabled

    ✓ Reduced computation load

    ✓ Lower energy consumption

    ✓ Lower carbon footprint

    ✓ Sustainable AI processing
    """)

else:

    st.error("""
    Normal Mode Enabled

    ✗ High computation load

    ✗ Increased energy usage

    ✗ Larger carbon footprint
    """)

# ==========================================
# COMPARISON TABLE
# ==========================================
st.divider()

st.markdown("## 📈 Mode Comparison")

comparison_df = pd.DataFrame({

    "Metric": [
        "Processing Style",
        "Energy Usage",
        "Carbon Footprint",
        "Sustainability"
    ],

    "Eco Mode": [
        "Optimized",
        "Low",
        "0.002 g CO₂e",
        "High"
    ],

    "Normal Mode": [
        "Heavy Compute",
        "High",
        "0.085 g CO₂e",
        "Low"
    ]
})

st.dataframe(
    comparison_df,
    use_container_width=True
)

# ==========================================
# PREDICTION PREVIEW
# ==========================================
st.divider()

st.markdown("## 🤖 AI Prediction Sample")

preview_df = df.copy()

preview_df["Predicted_Sales"] = predictions.round(2)

st.dataframe(
    preview_df.head(10),
    use_container_width=True
)

# ==========================================
# SUSTAINABILITY SCORE
# ==========================================
st.divider()

st.markdown("## 🌱 Sustainability Score")

if eco_mode:
    score = 95
else:
    score = 55

st.progress(score / 100)

st.metric(
    "Green Computing Score",
    f"{score}/100"
)

# ==========================================
# FOOTER
# ==========================================
st.divider()

st.success(
    "⚡ Power & Efficiency Module Running Successfully"
)