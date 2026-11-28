
import streamlit as st
from datetime import date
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
# NUMBER TO WORDS CONVERSION
# --------------------------------------------------

ONES = [
    "zero", "one", "two", "three", "four", "five",
    "six", "seven", "eight", "nine", "ten",
    "eleven", "twelve", "thirteen", "fourteen",
    "fifteen", "sixteen", "seventeen", "eighteen",
    "nineteen"
]

TENS = [
    "", "", "twenty", "thirty", "forty",
    "fifty", "sixty", "seventy", "eighty", "ninety"
]

SCALES = [
    "", "thousand", "million", "billion", "trillion"
]


def number_to_words(number):

    if number == 0:
        return "zero"

    def convert_hundreds(n):
        words = []

        if n >= 100:
            words.append(ONES[n // 100])
            words.append("hundred")
            n %= 100

        if n >= 20:
            word = TENS[n // 10]
            if n % 10:
                word += "-" + ONES[n % 10]
            words.append(word)

        elif n > 0:
            words.append(ONES[n])

        return " ".join(words)

    parts = []
    scale_index = 0

    while number > 0:
        group = number % 1000

        if group:
            group_words = convert_hundreds(group)

            if SCALES[scale_index]:
                group_words += " " + SCALES[scale_index]

            parts.insert(0, group_words)

        number //= 1000
        scale_index += 1

    return " ".join(parts)


def amount_to_words(amount, currency):

    whole_amount = int(amount)
    cents = round((amount - whole_amount) * 100)

    if cents == 100:
        whole_amount += 1
        cents = 0

    words = number_to_words(whole_amount)

    currency_names = {
        "USD": ("US dollar", "US dollars"),
        "EUR": ("euro", "euros"),
        "VND": ("Vietnamese dong", "Vietnamese dong"),
        "GBP": ("British pound", "British pounds"),
        "SGD": ("Singapore dollar", "Singapore dollars"),
        "JPY": ("Japanese yen", "Japanese yen")
    }

    singular, plural = currency_names[currency]

    currency_name = singular if whole_amount == 1 else plural

    result = f"{words} {currency_name}"

    if cents > 0:
        result += f" and {number_to_words(cents)} cents"

    return result.capitalize()


# --------------------------------------------------
# CUSTOM DESIGN
# --------------------------------------------------

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background: #F4F6FA;
}

.block-container {
    max-width: 1180px;
    padding-top: 2rem;
    padding-bottom: 4rem;
}

header {
    visibility: hidden;
}

#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

/* Main header */

.hero {
    background: linear-gradient(120deg, #101E36, #1E3A60);
    padding: 35px 40px;
    border-radius: 22px;
    color: white;
    margin-bottom: 30px;
    box-shadow: 0 12px 30px rgba(16, 30, 54, 0.12);
}

.hero-title {
    font-size: 38px;
    font-weight: 800;
    letter-spacing: 1px;
    margin-bottom: 5px;
}

.hero-subtitle {
    font-size: 15px;
    color: #C3D0E2;
}

/* Section titles */

.section-title {
    font-size: 20px;
    font-weight: 700;
    color: #172B49;
    margin-top: 15px;
    margin-bottom: 15px;
}

/* Cards */

.info-card {
    background: white;
    border: 1px solid #E5EAF1;
    border-radius: 16px;
    padding: 22px;
    margin-bottom: 15px;
}

.amount-card {
    background: #EAF2FF;
    border: 1px solid #D7E5FC;
    border-radius: 14px;
    padding: 16px 20px;
    margin-top: 10px;
    margin-bottom: 20px;
}

.amount-label {
    font-size: 11px;
    font-weight: 700;
    color: #56749C;
    text-transform: uppercase;
    letter-spacing: 1px;
    margin-bottom: 7px;
}

.amount-words {
    font-size: 18px;
    font-weight: 700;
    color: #173B69;
}

/* Result card */

.result-card {
    background: linear-gradient(120deg, #142D4E, #24548B);
    color: white;
    padding: 28px;
    border-radius: 18px;
    margin-top: 15px;
    margin-bottom: 20px;
}

.result-label {
    font-size: 13px;
    color: #C8D8EB;
    margin-bottom: 8px;
}

.result-value {
    font-size: 34px;
    font-weight: 800;
}

/* Streamlit inputs */

div[data-baseweb="input"] {
    border-radius: 10px;
}

div[data-baseweb="select"] {
    border-radius: 10px;
}

.stButton > button {
    background: #1D416C;
    color: white;
    border: none;
    border-radius: 10px;
    padding: 12px 25px;
    font-weight: 700;
    width: 100%;
}

.stButton > button:hover {
    background: #28598E;
    color: white;
    border: none;
}

div[data-testid="stMetric"] {
    background: white;
    padding: 18px;
    border: 1px solid #E5EAF1;
    border-radius: 14px;
}

hr {
    border-color: #E5EAF1;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown("""
<div class="hero">
    <div class="hero-title">💎 VAULT</div>
    <div class="hero-subtitle">
        Your savings. Your strategy. Your future.
        <br>
        Calculate and understand the growth of your savings.
    </div>
</div>
""", unsafe_allow_html=True)


# --------------------------------------------------
# DEPOSIT INFORMATION
# --------------------------------------------------

st.markdown('<div class="section-title">01 — Your deposit</div>',
            unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    principal = st.number_input(
        "Initial deposit amount",
        min_value=0.0,
        value=10000.0,
        step=100.0,
        format="%.2f"
    )

with col2:
    currency = st.selectbox(
        "Currency",
        ["USD", "EUR", "VND", "GBP", "SGD", "JPY"]
    )

# Automatic amount conversion

if principal > 0:
    words = amount_to_words(principal, currency)

    st.markdown(f"""
    <div class="amount-card">
        <div class="amount-label">Your deposit in words</div>
        <div class="amount-words">{words}</div>
    </div>
    """, unsafe_allow_html=True)


col3, col4 = st.columns(2)

with col3:
    deposit_date = st.date_input(
        "Deposit date",
        value=date.today()
    )

with col4:
    withdrawal_date = st.date_input(
        "Withdrawal date",
        value=date.today().replace(year=date.today().year + 1)
    )


# --------------------------------------------------
# INTEREST RATE CONFIGURATION
# --------------------------------------------------

st.markdown('<div class="section-title">02 — Interest rate configuration</div>',
            unsafe_allow_html=True)

col5, col6 = st.columns(2)

with col5:
    interest_rate_type = st.selectbox(
        "Interest rate type",
        ["Fixed-term interest rate", "Non-term interest rate"]
    )

with col6:
    annual_rate = st.number_input(
        "Annual interest rate (%)",
        min_value=0.0,
        max_value=100.0,
        value=5.0,
        step=0.1
    )

if interest_rate_type == "Fixed-term interest rate":
    st.info(
        "The interest rate is assumed to remain fixed throughout the investment period."
    )
else:
    st.info(
        "For this simulation, the entered interest rate is assumed to remain constant. "
        "Actual non-term savings rates may change over time."
    )


# --------------------------------------------------
# INTEREST CALCULATION
# --------------------------------------------------

st.markdown('<div class="section-title">03 — Interest calculation</div>',
            unsafe_allow_html=True)

col7, col8 = st.columns(2)

with col7:
    interest_type = st.selectbox(
        "Interest calculation method",
        ["Simple Interest", "Compound Interest"]
    )

with col8:
    compounding_frequency = st.selectbox(
        "Compounding frequency",
        ["Annually", "Semi-annually", "Quarterly", "Monthly", "Daily"],
        disabled=(interest_type == "Simple Interest")
    )


# --------------------------------------------------
# INTEREST PAYMENT
# --------------------------------------------------

st.markdown('<div class="section-title">04 — Interest payment</div>',
            unsafe_allow_html=True)

payout_frequency = st.radio(
    "When would you like to receive your interest?",
    [
        "Monthly",
        "At the end of the term",
        "At the beginning of the term"
    ],
    horizontal=True
)

if payout_frequency == "Monthly":
    st.caption(
        "Interest is paid monthly and is not reinvested in the deposit."
    )

elif payout_frequency == "At the end of the term":
    st.caption(
        "The interest is paid together with the principal at maturity."
    )

else:
    st.caption(
        "The estimated interest is paid upfront, while the principal is returned at maturity. "
        "This is a simplified simulation."
    )


# --------------------------------------------------
# CALCULATION BUTTON
# --------------------------------------------------

st.markdown("---")

calculate_button = st.button(
    "Calculate my savings →",
    use_container_width=True
)


# --------------------------------------------------
# RESULTS
# --------------------------------------------------

if calculate_button:

    if principal <= 0:
        st.error("Please enter a deposit amount greater than zero.")

    elif withdrawal_date <= deposit_date:
        st.error("The withdrawal date must be after the deposit date.")

    else:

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

            st.markdown("---")

            st.markdown(
                '<div class="section-title">05 — Your savings results</div>',
                unsafe_allow_html=True
            )

            total_amount = result["total_amount"]
            interest_earned = result["interest_earned"]

            st.markdown(f"""
            <div class="result-card">
                <div class="result-label">Total amount received</div>
                <div class="result-value">
                    {total_amount:,.2f} {currency}
                </div>
            </div>
            """, unsafe_allow_html=True)

            col9, col10, col11 = st.columns(3)

            with col9:
                st.metric(
                    "Initial deposit",
                    f"{principal:,.2f} {currency}"
                )

            with col10:
                st.metric(
                    "Interest earned",
                    f"{interest_earned:,.2f} {currency}"
                )

            with col11:
                st.metric(
                    "Investment duration",
                    f"{result['duration_days']} days"
                )

            # Amount in words for the result

            st.markdown(f"""
            <div class="amount-card">
                <div class="amount-label">Total amount in words</div>
                <div class="amount-words">
                    {amount_to_words(total_amount, currency)}
                </div>
            </div>
            """, unsafe_allow_html=True)

            # Payment schedule

            st.markdown("### Interest payment schedule")

            if payout_frequency == "Monthly":

                st.dataframe(
                    result["payment_schedule"],
                    use_container_width=True,
                    hide_index=True
                )

            elif payout_frequency == "At the beginning of the term":

                st.success(
                    f"Interest received upfront: "
                    f"{interest_earned:,.2f} {currency}"
                )

                st.info(
                    f"Principal returned at maturity: "
                    f"{principal:,.2f} {currency}"
                )

            else:

                st.success(
                    f"Payment at maturity: "
                    f"{total_amount:,.2f} {currency}"
                )

            # Calculation details

            with st.expander("View calculation details"):

                st.write(f"**Interest method:** {interest_type}")
                st.write(f"**Interest rate:** {annual_rate:.2f}%")
                st.write(f"**Rate type:** {interest_rate_type}")
                st.write(f"**Payment frequency:** {payout_frequency}")
                st.write(f"**Deposit date:** {deposit_date}")
                st.write(f"**Withdrawal date:** {withdrawal_date}")
                st.write(f"**Duration:** {result['duration_days']} days")
                st.write(f"**Formula:** {result['formula']}")

            st.caption(
                "VAULT provides an educational estimate. Actual bank returns may differ "
                "depending on the bank's terms, fees, taxes and calculation conventions."
            )

        except (ValueError, KeyError) as error:
            st.error(f"Unable to calculate savings: {error}")

