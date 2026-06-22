import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="PredictX AI",
    page_icon="🏭",
    layout="wide"
)

st.title("🏭 PredictX AI")

st.subheader(
    "Digital Twin & Explainable Predictive Maintenance Platform"
)

st.info(
    "PredictX AI predicts machine failures before they occur, explains the root cause, and enables proactive maintenance through a Digital Twin dashboard."
)

df = pd.read_csv("data.csv")

def calculate_risk(temp, vibration, current):

    risk = 0

    if temp > 50:
        risk += 30

    if vibration > 5:
        risk += 40

    if current > 20:
        risk += 30

    return min(risk, 100)

df["Risk Score"] = df.apply(
    lambda row: calculate_risk(
        row["Temperature"],
        row["Vibration"],
        row["Current"]
    ),
    axis=1
)

def get_status(risk):

    if risk < 30:
        return "Healthy"

    elif risk < 80:
        return "Warning"

    else:
        return "Critical"

df["Status"] = df["Risk Score"].apply(get_status)

st.header("📊 Factory Overview")

total_machines = len(df)

critical_machines = len(
    df[df["Status"] == "Critical"]
)

warning_machines = len(
    df[df["Status"] == "Warning"]
)

healthy_machines = len(
    df[df["Status"] == "Healthy"]
)

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Machines",
    total_machines
)

col2.metric(
    "Critical",
    critical_machines
)

col3.metric(
    "Warning",
    warning_machines
)

col4.metric(
    "Healthy",
    healthy_machines
)

st.dataframe(
    df,
    use_container_width=True
)

st.header("📈 Machine Risk Analysis")

fig = px.bar(
    df,
    x="Machine",
    y="Risk Score",
    color="Status",
    text="Risk Score",
    title="Failure Risk by Machine"
)

fig.update_traces(
    textposition="outside"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.header("🖥 Digital Twin")

machine = st.selectbox(
    "Select Machine",
    df["Machine"]
)

selected = df[
    df["Machine"] == machine
].iloc[0]

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "🌡 Temperature",
        f"{selected['Temperature']} °C"
    )

with col2:
    st.metric(
        "⚙ Vibration",
        selected["Vibration"]
    )

with col3:
    st.metric(
        "⚡ Current",
        f"{selected['Current']} A"
    )

health_score = 100 - selected["Risk Score"]

if selected["Risk Score"] >= 80:
    rul = "2 Days"

elif selected["Risk Score"] >= 30:
    rul = "10 Days"

else:
    rul = "30+ Days"

col4, col5, col6 = st.columns(3)

with col4:
    st.metric(
        "❤️ Health Score",
        f"{health_score}%"
    )

with col5:
    st.metric(
        "⚠ Risk Score",
        f"{selected['Risk Score']}%"
    )

with col6:
    st.metric(
        "⏳ Remaining Useful Life",
        rul
    )

if selected["Status"] == "Healthy":
    st.success("Machine Status: 🟢 Healthy")

elif selected["Status"] == "Warning":
    st.warning("Machine Status: 🟡 Warning")

else:
    st.error("Machine Status: 🔴 Critical")

st.header("🧠 Explainable AI")

total = (
    selected["Temperature"]
    + (selected["Vibration"] * 10)
    + selected["Current"]
)

temp_contribution = (
    selected["Temperature"] / total
) * 100

vibration_contribution = (
    (selected["Vibration"] * 10) / total
) * 100

current_contribution = (
    selected["Current"] / total
) * 100

explain_df = pd.DataFrame({
    "Factor": [
        "Temperature",
        "Vibration",
        "Current"
    ],
    "Contribution": [
        temp_contribution,
        vibration_contribution,
        current_contribution
    ]
})

fig2 = px.pie(
    explain_df,
    names="Factor",
    values="Contribution",
    title="Root Cause Contribution Analysis"
)

st.plotly_chart(
    fig2,
    use_container_width=True
)

st.header("🛠 Smart Maintenance Recommendation")

risk = selected["Risk Score"]

if risk >= 80:

    st.error("""
HIGH FAILURE RISK DETECTED

Recommended Actions:

• Inspect machine immediately

• Check bearings and rotating parts

• Verify cooling system

• Schedule maintenance within 24 hours

• Continuous monitoring required
""")

elif risk >= 30:

    st.warning("""
MODERATE FAILURE RISK DETECTED

Recommended Actions:

• Schedule preventive maintenance

• Increase monitoring frequency

• Inspect vibration levels

• Review operating conditions
""")

else:

    st.success("""
MACHINE OPERATING NORMALLY

Recommended Actions:

• Continue routine monitoring

• Follow standard maintenance schedule

• No immediate action required
""")

st.markdown("---")

st.header("🚀 Business Impact")

st.markdown("""
✅ Reduce Unplanned Downtime by up to 30%

✅ Lower Maintenance Costs

✅ Improve Equipment Reliability

✅ Enable Proactive Maintenance

✅ Increase Factory Productivity

✅ Improve Decision Making Through Explainable AI
""")

st.markdown("---")

st.markdown(
    """
**PredictX AI** combines Digital Twin Visualization, Predictive Maintenance,
Explainable AI, Remaining Useful Life Estimation, and Smart Recommendations
to help industries prevent machine failures before they occur.
"""
)