
import streamlit as st
from datetime import date, timedelta
from calculator import calculate_savings

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="VAULT | Savings Calculator",
    page_icon="💎",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --------------------------------------------------
# CUSTOM DESIGN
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

.main-title {
    font-size: 38px;
    font-weight: 800;
    color: #142D4E;
}

.subtitle {
    color: #718096;
    font-size: 16px;
    margin-bottom: 25px;
}

.info-card {
    background: #EAF1F9;
    padding: 16px;
    border-radius: 12px;
    border-left: 4px solid #3273B9;
    margin: 10px 0 20px 0;
    color: #29415E;
    font-size: 14px;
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
    font-size: 15px;
}

.result-amount {
    color: white;
    font-size: 38px;
    font-weight: 800;
}

.result-interest {
    color: #83E1B0;
    font-size: 16px;
    margin-top: 10px;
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

div[data-testid="stForm"] {
    background: white;
    padding: 25px;
    border-radius: 18px;
    border: 1px solid #E5EAF1;
}

div[data-testid="stFormSubmitButton"] > button {
    background-color: #176B52;
    color: white;
    border: none;
    border-radius: 10px;
    min-height: 48px;
    font-weight: 700;
}

div[data-testid="stFormSubmitButton"] > button:hover {
    background-color: #10513E;
    color: white;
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
        "Interest rate type",
        [
            "Fixed-term interest rate",
            "Non-term interest rate"
        ]
    )

    if interest_rate_type == "Fixed-term interest rate":
        st.markdown("""
        <div class="info-card">
        <b>Fixed-term deposit</b><br>
        The annual interest rate is fixed for the agreed
        deposit period and remains unchanged.
        </div>
        """, unsafe_allow_html=True)

        rate_label = "Fixed annual interest rate (%)"

    else:
        st.markdown("""
        <div class="info-card">
        <b>Non-term savings account</b><br>
        The account has no fixed contractual maturity.
        The bank may change the interest rate. This simulation
        assumes that the entered rate remains constant.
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

    interest_type = st.selectbox(
        "Interest calculation method",
        ["Simple Interest", "Compound Interest"]
    )

    compounding_frequency = None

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

    st.divider()

    st.subheader("04 — Interest payment frequency")

    payout_frequency = st.radio(
        "When would you like to receive your interest?",
        [
            "Monthly",
            "At the end of the term",
            "At the beginning of the term"
        ],
        horizontal=False
    )

    if payout_frequency == "Monthly":
        st.markdown("""
        <div class="info-card">
        <b>Monthly payment</b><br>
        Interest is paid at each monthly anniversary.
        Any final partial month is paid at the withdrawal date.
        Paid interest is not reinvested.
        </div>
        """, unsafe_allow_html=True)

    elif payout_frequency == "At the end of the term":
        st.markdown("""
        <div class="info-card">
        <b>Payment at maturity</b><br>
        The principal and all earned interest are paid together
        on the withdrawal date.
        </div>
        """, unsafe_allow_html=True)

    else:
        st.markdown("""
        <div class="info-card">
        <b>Upfront interest payment</b><br>
        The projected interest is paid at the beginning.
        The initial principal is returned on the withdrawal date.
        This is a simplified advance-interest simulation.
        </div>
        """, unsafe_allow_html=True)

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
            compounding_frequency=compounding_frequency,
            payout_frequency=payout_frequency
        )

        st.divider()
        st.markdown("## Your savings overview")

        st.markdown(
            f"""
            <div class="result-card">
                <h3>TOTAL INTEREST + PRINCIPAL RECEIVED</h3>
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

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Initial capital",
            f"{currency} {result['principal']:,.2f}"
        )

        col2.metric(
            "Interest earned",
            f"{currency} {result['interest_earned']:,.2f}"
        )

        col3.metric(
            "Investment duration",
            f"{result['duration_days']} days"
        )

        st.markdown("### Payment breakdown")

        if payout_frequency == "Monthly":

            st.write(
                f"**Total monthly interest payments:** "
                f"{currency} {result['interest_earned']:,.2f}"
            )

            st.write(
                f"**Principal returned on withdrawal:** "
                f"{currency} {result['principal']:,.2f}"
            )

            st.dataframe(
                result["payment_schedule"],
                use_container_width=True,
                hide_index=True
            )

        elif payout_frequency == "At the end of the term":

            st.write(
                f"**Payment date:** {withdrawal_date.strftime('%d %B %Y')}"
            )

            st.write(
                f"**Total payment:** "
                f"{currency} {result['total_amount']:,.2f}"
            )

        else:

            st.write(
                f"**Interest paid upfront:** "
                f"{currency} {result['interest_earned']:,.2f}"
            )

            st.write(
                f"**Payment date:** {deposit_date.strftime('%d %B %Y')}"
            )

            st.write(
                f"**Principal returned at maturity:** "
                f"{currency} {result['principal']:,.2f}"
            )

        st.markdown("### Investment summary")

        col4, col5 = st.columns(2)

        with col4:
            st.write("**Deposit date**")
            st.write(deposit_date.strftime("%d %B %Y"))

            st.write("**Interest rate type**")
            st.write(interest_rate_type)

            st.write("**Annual interest rate**")
            st.write(f"{annual_rate:.3f}%")

        with col5:
            st.write("**Withdrawal date**")
            st.write(withdrawal_date.strftime("%d %B %Y"))

            st.write("**Interest method**")
            st.write(interest_type)

            st.write("**Interest payment frequency**")
            st.write(payout_frequency)

        with st.expander("Calculation details"):
            st.write("**Formula used:**")
            st.code(result["formula"])

            st.write(
                f"Duration: {result['time_in_years']:.6f} years"
            )

            st.write(
                "Day-count convention: Actual/365"
            )

        st.success("Your savings simulation is complete!")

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
