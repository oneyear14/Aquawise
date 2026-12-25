import streamlit as st

# -----------------------------
# AQUAWISE - HOUSEHOLD WATER
# FOOTPRINT CALCULATOR
# -----------------------------

st.set_page_config(
    page_title="AquaWise",
    page_icon="💧",
    layout="wide"
)

st.title("💧 AquaWise")
st.subheader("Predictive Household Water Footprint Calculator")

st.write(
    "Estimate your household's daily and monthly water "
    "consumption and discover ways to conserve water."
)

st.info(
    "Note: These calculations use assumed litres-per-use values. "
    "They are estimates for awareness, not actual meter readings."
)

# Water consumption assumptions
BATHING_LITRES = 50
TOILET_LITRES = 6
DISHWASHING_LITRES = 15
LAUNDRY_LITRES = 60

st.sidebar.header("🏠 Household Information")

members = st.sidebar.number_input(
    "Number of household members",
    min_value=1,
    max_value=50,
    value=4,
    step=1
)

st.sidebar.header("🚿 Daily Water Usage")

bathing = st.sidebar.number_input(
    "Bathing frequency (per person per day)",
    min_value=0,
    max_value=20,
    value=1
)

toilet = st.sidebar.number_input(
    "Toilet flushes (per person per day)",
    min_value=0,
    max_value=30,
    value=4
)

cooking = st.sidebar.number_input(
    "Cooking and drinking (litres per person per day)",
    min_value=0.0,
    max_value=500.0,
    value=10.0,
    step=1.0
)

dishes = st.sidebar.number_input(
    "Dishwashing frequency (per household per day)",
    min_value=0,
    max_value=30,
    value=1
)

laundry = st.sidebar.number_input(
    "Laundry loads (per household per week)",
    min_value=0,
    max_value=50,
    value=3
)

st.sidebar.header("🎯 Water Usage Target")

target = st.sidebar.number_input(
    "Daily household target (litres)",
    min_value=0.0,
    max_value=100000.0,
    value=400.0,
    step=10.0
)

# -----------------------------
# CALCULATIONS
# -----------------------------

bath_total = members * bathing * BATHING_LITRES

toilet_total = members * toilet * TOILET_LITRES

cooking_total = members * cooking

dish_total = dishes * DISHWASHING_LITRES

laundry_total = (laundry * LAUNDRY_LITRES) / 7

# Category-wise daily consumption
water_usage = {
    "Bathing": bath_total,
    "Toilet": toilet_total,
    "Cooking & Drinking": cooking_total,
    "Dishwashing": dish_total,
    "Laundry": laundry_total
}

daily_total = sum(water_usage.values())
monthly_total = daily_total * 30

# -----------------------------
# RESULTS
# -----------------------------

st.header("📊 Your Water Consumption")

col1, col2 = st.columns(2)

col1.metric(
    "Daily Water Consumption",
    f"{daily_total:,.2f} L"
)

col2.metric(
    "Monthly Water Consumption",
    f"{monthly_total:,.2f} L"
)

st.divider()

# Category breakdown
st.header("📌 Category-wise Water Usage")

for category, amount in water_usage.items():
    percentage = (
        (amount / daily_total) * 100
        if daily_total > 0 else 0
    )

    st.write(
        f"**{category}:** {amount:,.2f} litres/day "
        f"({percentage:.1f}%)"
    )

# Chart
st.subheader("Water Usage Chart")

st.bar_chart(
    water_usage,
    horizontal=True
)

st.divider()

# -----------------------------
# TARGET COMPARISON
# -----------------------------

st.header("🎯 Target Comparison")

if target == 0:
    st.warning("Please enter a target greater than zero.")
elif daily_total > target:
    difference = daily_total - target

    st.warning(
        f"Your household is using {difference:,.2f} litres "
        "above your daily target."
    )

elif daily_total < target:
    difference = target - daily_total

    st.success(
        f"Your household is using {difference:,.2f} litres "
        "below your daily target."
    )

else:
    st.success("Your household is exactly at its daily target!")

st.divider()

# -----------------------------
# HIGHEST CONSUMING ACTIVITY
# -----------------------------

st.header("🔍 Water Consumption Analysis")

if daily_total > 0:
    highest_activity = max(
        water_usage,
        key=water_usage.get
    )

    st.write(
        f"Your highest water-consuming activity is "
        f"**{highest_activity}**."
    )
else:
    st.write("Enter your water usage to see the analysis.")

# -----------------------------
# CONSERVATION TIPS
# -----------------------------

st.header("🌱 Water Conservation Tips")

tips = {
    "Bathing": "Try reducing unnecessary water flow while bathing.",
    "Toilet": "Avoid unnecessary flushing and check for leaks.",
    "Cooking & Drinking": "Avoid wasting water while washing food.",
    "Dishwashing": "Avoid keeping the tap running continuously.",
    "Laundry": "Run the washing machine with full loads where practical."
}

if daily_total > 0:
    st.write(tips[highest_activity])

st.caption(
    "AquaWise | SDG 6: Clean Water and Sanitation"
)

# Download AquaWise Report

report = f"""
========================================
              AQUAWISE
 Predictive Household Water Footprint
========================================

SDG 6: Clean Water and Sanitation

           WATER USAGE REPORT

----------------------------------------
1. HOUSEHOLD DETAILS
----------------------------------------

Household Members: {members}

----------------------------------------
2. DAILY WATER CONSUMPTION
----------------------------------------

Bathing: {bath_total:.2f} L/day
Toilet: {toilet_total:.2f} L/day
Cooking & Drinking: {cooking_total:.2f} L/day
Dishwashing: {dish_total:.2f} L/day
Laundry: {laundry_total:.2f} L/day

----------------------------------------
3. TOTAL CONSUMPTION
----------------------------------------

Daily Total: {daily_total:.2f} litres
Monthly Total: {monthly_total:.2f} litres

----------------------------------------
4. TARGET COMPARISON
----------------------------------------

Daily Target: {target:.2f} litres
Difference: {abs(daily_total-target):.2f} litres

Status: {"Above target" if daily_total > target else "Below target" if daily_total < target else "At target"}

----------------------------------------
5. WATER USAGE ANALYSIS
----------------------------------------

Highest Consumption Activity:
{highest_activity}

----------------------------------------
6. CONSERVATION SUGGESTION
----------------------------------------

{tips[highest_activity]}

----------------------------------------

Note: Values are estimates based on
assumed litres-per-use values and are
not actual meter readings.

========================================
          THANK YOU - AQUAWISE
========================================
"""

st.download_button(
    label="📥 Download Complete AquaWise Report",
    data=report,
    file_name="AquaWise_Complete_Report.txt",
    mime="text/plain"
)