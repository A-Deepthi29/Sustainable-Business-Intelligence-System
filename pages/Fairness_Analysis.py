import streamlit as st
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

# ==========================================
# PAGE CONFIG
# ==========================================
st.set_page_config(
    page_title="Fairness Analysis",
    page_icon="⚖️",
    layout="wide"
)

# ==========================================
# PAGE HEADER
# ==========================================
st.title("⚖️ Fairness Analysis")
st.subheader("Responsible AI & Bias Detection")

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

df = load_data()

# ==========================================
# MODEL TRAINING
# ==========================================
X = df[["Temperature_C"]]
y = df["Cups_Bought"]

model = LinearRegression()
model.fit(X, y)

predictions = model.predict(X)

df["Predicted_Sales"] = predictions

# ==========================================
# FAIRNESS CALCULATION
# ==========================================
youth_preds = df[
    df["Age_Group"] == "Youth"
]["Predicted_Sales"].mean()

senior_preds = df[
    df["Age_Group"] == "Senior"
]["Predicted_Sales"].mean()

fairness_score = min(
    youth_preds,
    senior_preds
) / max(
    youth_preds,
    senior_preds
)

# ==========================================
# ACCURACY CALCULATION
# ==========================================
mae = mean_absolute_error(
    y,
    predictions
)

# ==========================================
# FAIRNESS DASHBOARD
# ==========================================
st.markdown("## 📊 Fairness Metrics")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Fairness Score",
        f"{fairness_score:.2f}"
    )

with col2:
    st.metric(
        "Youth Prediction Avg",
        f"{youth_preds:.2f}"
    )

with col3:
    st.metric(
        "Senior Prediction Avg",
        f"{senior_preds:.2f}"
    )

# ==========================================
# FAIRNESS RESULT
# ==========================================
st.divider()

st.markdown("## ⚖️ Bias Detection Result")

if fairness_score >= 0.80:

    st.success("""
    Fairness Test PASSED

    ✓ Predictions are balanced

    ✓ No significant age-group bias

    ✓ Responsible AI criteria satisfied
    """)

else:

    st.error("""
    Fairness Test FAILED

    ✗ Bias detected

    ✗ Predictions differ significantly

    ✗ Further investigation required
    """)

# ==========================================
# ACCURACY AUDIT
# ==========================================
st.divider()

st.markdown("## 📋 Accuracy Audit")

st.metric(
    "Mean Absolute Error (MAE)",
    f"{mae:.2f}"
)

if mae < 3:
    st.success("Model accuracy is acceptable.")
else:
    st.warning("Model accuracy needs improvement.")

# ==========================================
# GROUP COMPARISON
# ==========================================
st.divider()

st.markdown("## 👥 Group Comparison")

comparison_df = pd.DataFrame({
    "Age Group": ["Youth", "Senior"],
    "Average Prediction": [
        round(youth_preds, 2),
        round(senior_preds, 2)
    ]
})

st.dataframe(
    comparison_df,
    use_container_width=True
)

# ==========================================
# DATA PREVIEW
# ==========================================
st.divider()

st.markdown("## 🤖 Prediction Sample")

preview_df = df[
    [
        "Age_Group",
        "Temperature_C",
        "Cups_Bought",
        "Predicted_Sales"
    ]
].head(15)

st.dataframe(
    preview_df,
    use_container_width=True
)

# ==========================================
# RESPONSIBLE AI SCORE
# ==========================================
st.divider()

st.markdown("## 🌱 Responsible AI Score")

if fairness_score >= 0.80:
    ai_score = 95
else:
    ai_score = 60

st.progress(ai_score / 100)

st.metric(
    "Responsible AI Rating",
    f"{ai_score}/100"
)

# ==========================================
# FINAL SUMMARY
# ==========================================
st.divider()

summary = pd.DataFrame({
    "Check": [
        "Bias Detection",
        "Fairness Validation",
        "Accuracy Audit",
        "Responsible AI"
    ],
    "Status": [
        "Passed" if fairness_score >= 0.80 else "Failed",
        "Passed" if fairness_score >= 0.80 else "Failed",
        "Passed" if mae < 3 else "Review",
        "Compliant" if fairness_score >= 0.80 else "Needs Review"
    ]
})

st.markdown("## 📑 Audit Summary")

st.dataframe(
    summary,
    use_container_width=True
)

# ==========================================
# FOOTER
# ==========================================
st.divider()

st.success(
    "⚖️ Fairness Analysis Module Running Successfully"
)