
import streamlit as st
import pandas as pd

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="Smart Electricity Saver",
    page_icon="⚡",
    layout="wide"
)

# ---------------- HEADER ----------------

st.title("⚡ Smart Electricity Saver")
st.caption("Electricity Monitoring & Estimated Bill Dashboard")

st.info(
    "MVP Demonstration Mode: Enter sample electricity readings "
    "and tariff manually. Actual automatic readings will be "
    "connected through hardware installation."
)

# ---------------- SIDEBAR INPUTS ----------------

st.sidebar.header("⚙️ Dashboard Settings")

st.sidebar.subheader("Electricity Readings")

units = st.sidebar.number_input(
    "Electricity Units Consumed",
    min_value=0.0,
    value=100.0,
    step=1.0
)

tariff = st.sidebar.number_input(
    "Per Unit Tariff (Rs.)",
    min_value=0.0,
    value=40.0,
    step=1.0
)

st.sidebar.subheader("Consumption Alert")

alert_limit = st.sidebar.number_input(
    "Daily Usage Alert Limit",
    min_value=1,
    value=15,
    step=1
)

# ---------------- BILL CALCULATION ----------------

estimated_bill = units * tariff

# ---------------- MAIN METRICS ----------------

st.subheader("📊 Electricity Overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Units Consumed",
        f"{units:,.0f} Units"
    )

with col2:
    st.metric(
        "Per Unit Tariff",
        f"Rs. {tariff:,.2f}"
    )

with col3:
    st.metric(
        "Estimated Energy Cost",
        f"Rs. {estimated_bill:,.2f}"
    )

st.caption(
    "Estimated Energy Cost = Units Consumed × Per Unit Tariff. "
    "Taxes and additional charges are not included."
)

st.divider()

# ---------------- WEEKLY CONSUMPTION ----------------

st.subheader("📈 Weekly Electricity Consumption")

weekly_data = pd.DataFrame({
    "Day": [
        "Monday", "Tuesday", "Wednesday",
        "Thursday", "Friday", "Saturday", "Sunday"
    ],
    "Units": [10, 12, 8, 15, 20, 18, 17]
})

st.bar_chart(
    weekly_data.set_index("Day")
)

st.caption(
    "Weekly graph currently displays sample daily readings. "
    "Real daily readings will update it after hardware and "
    "database integration."
)

st.divider()

# ---------------- HIGH USAGE ALERT ----------------

st.subheader("🚨 High Consumption Alert")

high_usage = weekly_data[
    weekly_data["Units"] > alert_limit
]

if not high_usage.empty:
    st.warning(
        f"High consumption detected on "
        f"{len(high_usage)} day(s)."
    )

    for _, row in high_usage.iterrows():
        st.write(
            f"⚠️ {row['Day']}: {row['Units']} Units"
        )
else:
    st.success(
        "Your sample daily consumption is within the set limit."
    )

st.divider()

# ---------------- SAVING TIPS ----------------

st.subheader("💡 Electricity Saving Tips")

tips = [
    "Switch off lights and fans when not in use.",
    "Use energy-efficient LED bulbs.",
    "Avoid keeping appliances on standby.",
    "Use energy-efficient appliances.",
    "Monitor your electricity consumption regularly."
]

for tip in tips:
    st.write(f"✅ {tip}")

st.divider()

# ---------------- FOOTER ----------------

st.caption(
    "Smart Electricity Saver | MVP Demonstration Project"
)
