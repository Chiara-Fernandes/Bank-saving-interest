
import streamlit as st
from calculator import calculate_savings

# Page configuration
st.set_page_config(
    page_title="Bank Savings Calculator",
    page_icon="💰",
    layout="centered"
)

# Application title
st.title("💰 Bank Savings Calculator")
st.write(
    "Calculate how much money you will receive "
    "at the end of your savings term."
)

st.divider()

# User inputs
st.header("Your Savings Details")

col1, col2 = st.columns(2)

with col1:
    principal = st.number_input(
        "Initial Deposit",
        min_value=0.01,
        value=10000.00,
        step=100.00
    )

    duration = st.number_input(
        "Savings Term",
        min_value=0.01,
        value=3.0,
        step=1.0
    )

    duration_unit = st.selectbox(
        "Term Unit",
        ["Years", "Months", "Days"]
    )

with col2:
    annual_rate = st.number_input(
        "Annual Interest Rate (%)",
        min_value=0.0,
        value=5.0,
        step=0.1
    )

    interest_type = st.selectbox(
        "Interest Type",
        ["Simple Interest", "Compound Interest"]
    )

    currency = st.selectbox(
        "Currency",
        ["USD", "EUR", "VND", "GBP", "SGD", "JPY"]
    )

# Compounding frequency
compounding_frequency = None

if interest_type == "Compound Interest":
    compounding_frequency = st.selectbox(
        "Compounding Frequency",
        [
            "Annually",
            "Semi-annually",
            "Quarterly",
            "Monthly",
            "Daily"
        ]
    )

st.divider()

# Calculate button
if st.button("Calculate My Savings", use_container_width=True):

    try:
        result = calculate_savings(
            principal=principal,
            annual_rate=annual_rate / 100,
            duration=duration,
            duration_unit=duration_unit,
            interest_type=interest_type,
            compounding_frequency=compounding_frequency
        )

        st.header("Your Savings Results")

        # Main result
        st.metric(
            label="Total Amount at Maturity",
            value=f"{currency} {result['total_amount']:,.2f}",
            delta=f"{currency} {result['interest_earned']:,.2f} interest earned"
        )

        col1, col2 = st.columns(2)

        col1.metric(
            "Initial Capital",
            f"{currency} {result['principal']:,.2f}"
        )

        col2.metric(
            "Interest Earned",
            f"{currency} {result['interest_earned']:,.2f}"
        )

        st.success(
            f"Congratulations! You will receive "
            f"{currency} {result['total_amount']:,.2f} "
            f"at the end of your savings term."
        )

        with st.expander("Calculation Details"):
            st.write(f"Interest method: {interest_type}")
            st.write(f"Annual rate: {annual_rate}%")
            st.write(f"Duration: {result['time_in_years']:.4f} years")
            st.write(f"Formula: {result['formula']}")

    except ValueError as error:
        st.error(str(error))

st.divider()

st.caption(
    "Disclaimer: This calculator provides estimates only. "
    "Actual bank returns may vary depending on fees, taxes "
    "and banking conditions."
)
