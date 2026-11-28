
import streamlit as st
from datetime import date, timedelta
from calculator import calculate_savings

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Vault | Savings Calculator",
    page_icon="💎",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --------------------------------------------------
# CUSTOM CSS - PREMIUM BANKING DESIGN
# --------------------------------------------------

st.markdown("""
<style>

.stApp {
    background-color: #F4F7FB;
    color: #172B4D;
}

.block-container {
    max-width: 1100px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1, h2, h3 {
    color: #142D4E !important;
    font-family: Arial, sans-serif;
}

.main-title {
    font-size: 38px;
    font-weight: 800;
    color: #142D4E;
    margin-bottom: 5px;
}

.subtitle {
    color: #718096;
    font-size: 16px;
    margin-bottom: 25px;
}

.section-card {
    background: white;
    padding: 25px;
    border-radius: 18px;
    border: 1px solid #E5EAF1;
    margin-bottom: 20px;
}

.result-card {
    background: linear-gradient(135deg, #142D4E, #234F7D);
    padding: 30px;
    border-radius: 20px;
    color: white;
    margin-top: 20px;
    margin-bottom: 20px;
}

.result-card h3 {
    color: #DCE8F5 !important;
    font-size: 16px;
    font-weight: 500;
}

.result-amount {
    color: white;
    font-size: 38px;
    font-weight: 800;
    margin-top: 10px;
}

.result-interest {
    color: #83E1B0;
    font-size: 16px;
    margin-top: 10px;
}

.info-card {
    background: #EAF1F9;
    padding: 15px;
    border-radius: 12px;
    border-left: 4px solid #3273B9;
    margin: 10px 0 20px 0;
    color: #29415E;
    font-size: 14px;
}

div[data-testid="stForm"] {
    background: white;
    padding: 25px;
    border-radius: 18px;
    border: 1px solid #E5EAF1;
}

div.stButton > button,
div[data-testid="stFormSubmitButton"] > button {
    background-color: #176B52;
    color: white;
    border: none;
    border-radius: 10px;
    padding: 12px;
    font-weight: 700;
    min-height: 48px;
}

div.stButton > button:hover,
div[data-testid="stFormSubmitButton"] > button:hover {
    background-color: #10513E;
    color: white;
    border: none;
}

div[data-testid="stMetric"] {
    background: white;
    padding: 18px;
    border-radius: 14px;
    border: 1px solid #E5EAF1;
}

div[data-testid="stMetricValue"] {
    color: #176B52;
}

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown("""
<div style="display:flex; align-items:center; gap:12px;">
    <div style="font-size:38px;">💎</div>
    <div>
        <div style="font-size:27px; font-weight:800; color:#142D4E;">
            VAULT
        </div>
        <div style="font-size:12px; color:#718096; letter-spacing:2px;">
            SMART SAVINGS CALCULATOR
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="main-title">Grow your savings.</div>
<div class="subtitle">
    Simulate your bank deposit and discover how much you can earn.
</div>
""", unsafe_allow_html=True)

st.divider()


# --------------------------------------------------
# INPUT FORM
# --------------------------------------------------

with st.form("savings_form"):

    st.subheader("01 — Your deposit")

    col1, col2 = st.columns(2)

    with col1:

        principal = st.number_input(
            "Initial deposit",
            min_value=0.01,
            value=10000.00,
            step=100.00,
            format="%.2f"
        )

        deposit_date = st.date_input(
            "Deposit date",
            value=date.today()
        )

    with col2:

        currency = st.selectbox(
            "Currency",
            ["USD", "EUR", "VND", "GBP", "SGD", "JPY"]
        )

        withdrawal_date = st.date_input(
            "Withdrawal date",
            value=date.today() + timedelta(days=365)
        )

    st.divider()

    st.subheader("02 — Interest rate configuration")

    interest_rate_type = st.selectbox(
        "Choose your interest rate type",
        [
            "Fixed-term interest rate",
            "Non-term interest rate"
        ]
    )

    if interest_rate_type == "Fixed-term interest rate":

        st.markdown("""
        <div class="info-card">
        <b>Fixed-term deposit</b><br>
        Your annual interest rate is fixed for the agreed
        deposit period. The rate remains unchanged throughout
        the investment term.
        </div>
        """, unsafe_allow_html=True)

        rate_label = "Fixed annual interest rate (%)"

    else:

        st.markdown("""
        <div class="info-card">
        <b>Non-term savings account</b><br>
        Your savings have no fixed contractual maturity.
        The interest rate may be changed by the bank.
        The calculation assumes that the rate you enter
        remains unchanged throughout the simulated period.
        </div>
        """, unsafe_allow_html=True)

        rate_label = "Current annual interest rate (%)"

    annual_rate = st.number_input(
        rate_label,
        min_value=0.0,
        value=5.0,
        step=0.1,
        format="%.3f"
    )

    st.divider()

    st.subheader("03 — Interest calculation")

    col3, col4 = st.columns(2)

    with col3:

        interest_type = st.selectbox(
            "Interest calculation method",
            [
                "Simple Interest",
                "Compound Interest"
            ]
        )

    with col4:

        if interest_type == "Compound Interest":

            compounding_frequency = st.selectbox(
                "Compounding frequency",
                [
                    "Annually",
                    "Semi-annually",
                    "Quarterly",
                    "Monthly",
                    "Daily"
                ]
            )

        else:

            compounding_frequency = None

            st.selectbox(
                "Compounding frequency",
                ["Not applicable"],
                disabled=True
            )

    st.divider()

    calculate_button = st.form_submit_button(
        "Calculate my savings →",
        use_container_width=True
    )


# --------------------------------------------------
# RESULTS
# --------------------------------------------------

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

        st.markdown("## Your savings overview")

        st.markdown(
            f"""
            <div class="result-card">
                <h3>TOTAL AMOUNT AT WITHDRAWAL</h3>
                <div class="result-amount">
                    {currency} {result['total_amount']:,.2f}
                </div>
                <div class="result-interest">
                    + {currency} {result['interest_earned']:,.2f}
                    interest earned
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        # Financial metrics
        col5, col6, col7 = st.columns(3)

        col5.metric(
            "Initial capital",
            f"{currency} {result['principal']:,.2f}"
        )

        col6.metric(
            "Interest earned",
            f"{currency} {result['interest_earned']:,.2f}"
        )

        col7.metric(
            "Investment duration",
            f"{result['duration_days']} days"
        )

        st.markdown("### Investment summary")

        summary_col1, summary_col2 = st.columns(2)

        with summary_col1:

            st.write("**Deposit date**")
            st.write(deposit_date.strftime("%d %B %Y"))

            st.write("**Interest rate type**")
            st.write(interest_rate_type)

            st.write("**Annual interest rate**")
            st.write(f"{annual_rate:.3f}%")

        with summary_col2:

            st.write("**Withdrawal date**")
            st.write(withdrawal_date.strftime("%d %B %Y"))

            st.write("**Interest method**")
            st.write(interest_type)

            st.write("**Compounding frequency**")
            st.write(compounding_frequency or "Not applicable")

        with st.expander("View calculation details"):

            st.write("**Formula used:**")
            st.code(result["formula"])

            st.write(
                f"Investment duration: {result['time_in_years']:.6f} years"
            )

            st.write(
                f"Interest earned: {currency} "
                f"{result['interest_earned']:,.2f}"
            )

        st.success(
            "Your savings simulation has been calculated successfully!"
        )

    except ValueError as error:

        st.error(str(error))


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.markdown("""
<div style="text-align:center; color:#8492A6; font-size:12px;">
    VAULT — SMART SAVINGS CALCULATOR<br>
    Financial simulation tool | For educational purposes only
</div>
""", unsafe_allow_html=True)

