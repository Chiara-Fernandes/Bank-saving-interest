
import streamlit as st
from datetime import date, timedelta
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
    "when withdrawing your savings."
)

st.divider()

st.header("Your Savings Details")

with st.form("savings_form"):

    # Initial deposit
    st.subheader("1. Deposit Information")

    col1, col2 = st.columns(2)

    with col1:
        principal = st.number_input(
            "Initial Deposit",
            min_value=0.01,
            value=10000.00,
            step=100.00
        )

        deposit_date = st.date_input(
            "Deposit Date",
            value=date.today()
        )

    with col2:
        currency = st.selectbox(
            "Currency",
            ["USD", "EUR", "VND", "GBP", "SGD", "JPY"]
        )

        withdrawal_date = st.date_input(
            "Withdrawal Date",
            value=date.today() + timedelta(days=365)
        )

    st.divider()

    # Interest information
    st.subheader("2. Interest Information")

    col3, col4 = st.columns(2)

    with col3:
        annual_rate = st.number_input(
            "Annual Interest Rate (%)",
            min_value=0.0,
            value=5.0,
            step=0.1,
            format="%.3f"
        )

    with col4:
        interest_type = st.selectbox(
            "Interest Type",
            ["Simple Interest", "Compound Interest"]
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

    calculate_button = st.form_submit_button(
        "Calculate My Savings",
        use_container_width=True
    )


# Calculation
if calculate_button:

    try:

        result = calculate_savings(
            principal=principal,
            annual_rate=annual_rate / 100,
            deposit_date=deposit_date,
            withdrawal_date=withdrawal_date,
            interest_type=interest_type,
            compounding_frequency=compounding_frequency
        )

        st.divider()

        st.header("3. Your Savings Results")

        # Main result
        st.metric(
            label="Total Amount at Withdrawal",
            value=f"{currency} {result['total_amount']:,.2f}",
            delta=f"+{currency} {result['interest_earned']:,.2f}"
        )

        col5, col6 = st.columns(2)

        col5.metric(
            "Initial Capital",
            f"{currency} {result['principal']:,.2f}"
        )

        col6.metric(
            "Interest Earned",
            f"{currency} {result['interest_earned']:,.2f}"
        )

        st.success(
            f"You will receive **{currency} "
            f"{result['total_amount']:,.2f}** "
            f"on {withdrawal_date.strftime('%d/%m/%Y')}."
        )

        # Investment details
        st.subheader("Investment Summary")

        st.write(f"**Deposit date:** {deposit_date}")
        st.write(f"**Withdrawal date:** {withdrawal_date}")
        st.write(f"**Investment duration:** {result['duration_days']} days")
        st.write(f"**Interest rate:** {annual_rate}%")
        st.write(f"**Interest method:** {interest_type}")

        if compounding_frequency:
            st.write(
                f"**Compounding frequency:** {compounding_frequency}"
            )

        with st.expander("Calculation Details"):

            st.write("**Financial Formula:**")
            st.code(result["formula"])

            st.write(
                f"**Investment duration in years:** "
                f"{result['time_in_years']:.6f}"
            )

            st.write(
                f"**Interest earned:** "
                f"{currency} {result['interest_earned']:,.2f}"
            )

    except ValueError as error:

        st.error(str(error))


st.divider()

st.caption(
    "Disclaimer: This calculator provides estimated returns only. "
    "Actual bank returns may vary depending on fees, taxes, "
    "day-count conventions and banking conditions."
)
