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
# FUTURISTIC CUSTOM DESIGN
# --------------------------------------------------

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Space+Grotesk:wght@400;500;600;700&display=swap');

:root {
    --bg: #070B14;
    --panel: rgba(16, 25, 43, 0.82);
    --panel-strong: #101B2E;
    --line: rgba(124, 164, 220, 0.18);
    --text: #EAF2FF;
    --muted: #8EA3C2;
    --cyan: #56E4FF;
    --blue: #648BFF;
    --violet: #9B7BFF;
}

html, body, [class*="css"] {
    font-family: 'Space Grotesk', sans-serif;
    color: var(--text);
}

.stApp {
    background:
        radial-gradient(ellipse at 12% 4%, rgba(50, 112, 210, .20), transparent 32%),
        radial-gradient(ellipse at 90% 18%, rgba(99, 73, 190, .16), transparent 30%),
        linear-gradient(145deg, #070B14 0%, #0A1221 48%, #080D18 100%);
    color: var(--text);
}

.stApp:before {
    content: "";
    position: fixed;
    inset: 0;
    pointer-events: none;
    opacity: .16;
    background-image:
        linear-gradient(rgba(107, 153, 211, .10) 1px, transparent 1px),
        linear-gradient(90deg, rgba(107, 153, 211, .10) 1px, transparent 1px);
    background-size: 42px 42px;
    mask-image: linear-gradient(to bottom, black, transparent 82%);
}

.block-container {
    max-width: 1240px;
    padding-top: 2.4rem;
    padding-bottom: 5rem;
    position: relative;
    z-index: 1;
}

header, #MainMenu, footer {
    visibility: hidden;
}

/* HERO HEADER */

.hero {
    position: relative;
    overflow: hidden;
    background:
        radial-gradient(circle at 82% 20%, rgba(86, 228, 255, .20), transparent 28%),
        linear-gradient(115deg, rgba(17, 34, 61, .98), rgba(15, 24, 48, .94) 58%, rgba(37, 35, 78, .94));
    border: 1px solid rgba(111, 192, 255, .28);
    border-radius: 26px;
    padding: 42px 46px;
    margin-bottom: 34px;
    box-shadow: 0 24px 70px rgba(0, 0, 0, .34), inset 0 1px 0 rgba(255,255,255,.07);
}

.hero:after {
    content: "";
    position: absolute;
    width: 260px;
    height: 260px;
    right: -72px;
    top: -115px;
    border: 1px solid rgba(86, 228, 255, .24);
    border-radius: 50%;
    box-shadow: 0 0 0 26px rgba(86,228,255,.035), 0 0 0 54px rgba(86,228,255,.025), 0 0 65px rgba(86,228,255,.16);
}

.hero-title {
    font-size: clamp(38px, 5vw, 54px);
    font-weight: 700;
    letter-spacing: 5px;
    line-height: 1.1;
    margin-bottom: 12px;
    background: linear-gradient(90deg, #FFFFFF 5%, #8BEAFF 68%, #A9A0FF);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero-subtitle {
    font-size: 15px;
    line-height: 1.8;
    color: #B4C8E5;
    letter-spacing: .2px;
}

/* SECTION TITLES */

.section-title {
    display: flex;
    align-items: center;
    gap: 12px;
    color: #DDEBFF;
    font-size: 17px;
    font-weight: 700;
    letter-spacing: 1.1px;
    text-transform: uppercase;
    margin-top: 28px;
    margin-bottom: 18px;
}

.section-title:before {
    content: "";
    width: 4px;
    height: 22px;
    border-radius: 8px;
    background: linear-gradient(180deg, var(--cyan), var(--blue));
    box-shadow: 0 0 14px rgba(86,228,255,.55);
}

/* CARDS */

div[data-testid="stVerticalBlockBorderWrapper"],
div[data-testid="stMetric"],
.info-card {
    background: linear-gradient(145deg, rgba(18, 30, 51, .92), rgba(12, 21, 38, .92));
    border: 1px solid var(--line);
    border-radius: 18px;
    box-shadow: 0 12px 32px rgba(0,0,0,.16);
}

/* AMOUNT IN WORDS */

.amount-card {
    background: linear-gradient(110deg, rgba(27, 65, 93, .72), rgba(37, 43, 87, .72));
    border: 1px solid rgba(86, 228, 255, .28);
    border-radius: 16px;
    padding: 18px 22px;
    margin: 12px 0 22px;
    box-shadow: inset 0 1px 0 rgba(255,255,255,.05), 0 10px 30px rgba(0,0,0,.16);
}

.amount-label, .result-label {
    font-family: 'DM Mono', monospace;
    font-size: 10px;
    font-weight: 500;
    color: #83DFF4;
    text-transform: uppercase;
    letter-spacing: 1.8px;
    margin-bottom: 9px;
}

.amount-words {
    font-size: 17px;
    font-weight: 600;
    color: #F0F7FF;
    line-height: 1.5;
}

/* RESULT CARD */

.result-card {
    position: relative;
    overflow: hidden;
    background:
        radial-gradient(circle at 90% 15%, rgba(86,228,255,.20), transparent 30%),
        linear-gradient(115deg, #142D4B, #1B3970 58%, #302B68);
    color: white;
    padding: 30px 32px;
    border: 1px solid rgba(106, 205, 255, .34);
    border-radius: 20px;
    margin: 18px 0 22px;
    box-shadow: 0 18px 46px rgba(0,0,0,.28);
}

.result-value {
    font-size: clamp(30px, 4vw, 42px);
    font-weight: 700;
    letter-spacing: -.8px;
    color: #FFFFFF;
    text-shadow: 0 0 24px rgba(86,228,255,.18);
}

/* TEXT AND INPUTS */

label, .stMarkdown p, .stCaption, [data-testid="stWidgetLabel"] {
    color: #C2D2E9 !important;
}

.stCaption, small {
    color: var(--muted) !important;
}

input, textarea, div[data-baseweb="select"] > div {
    background: #0D1728 !important;
    color: #ECF5FF !important;
    border: 1px solid rgba(125, 164, 220, .25) !important;
    border-radius: 11px !important;
}

input:focus, textarea:focus {
    border-color: var(--cyan) !important;
    box-shadow: 0 0 0 1px rgba(86,228,255,.25) !important;
}

div[data-baseweb="select"] span {
    color: #ECF5FF !important;
}

/* CALCULATION BUTTON */

.stButton > button {
    background: linear-gradient(100deg, #39CDEB, #648BFF 58%, #9176F5);
    color: #06111F;
    border: 0;
    border-radius: 12px;
    min-height: 52px;
    padding: 13px 24px;
    font-weight: 700;
    letter-spacing: .3px;
    box-shadow: 0 8px 26px rgba(66, 160, 235, .24);
    transition: all .2s ease;
}

.stButton > button:hover {
    color: #06111F;
    border: 0;
    transform: translateY(-2px);
    box-shadow: 0 12px 32px rgba(66, 190, 245, .34);
}

/* METRICS */

div[data-testid="stMetric"] {
    padding: 18px 20px;
}

div[data-testid="stMetricLabel"] {
    color: #8FA9CB !important;
    font-size: 12px;
    letter-spacing: .7px;
    text-transform: uppercase;
}

div[data-testid="stMetricValue"] {
    color: #F0F7FF !important;
    font-weight: 700;
}

/* TABLES AND EXPANDERS */

div[data-testid="stDataFrame"] {
    border: 1px solid var(--line);
    border-radius: 14px;
    overflow: hidden;
}

div[data-testid="stExpander"] {
    background: rgba(15, 26, 45, .75);
    border: 1px solid var(--line);
    border-radius: 14px;
}

.stAlert {
    background: rgba(18, 42, 65, .8);
    border: 1px solid rgba(86, 228, 255, .22);
    color: #DCEEFF;
    border-radius: 12px;
}

/* DIVIDERS */

hr {
    border-color: rgba(124, 164, 220, .18);
}

/* RADIO BUTTONS */

.stRadio [role="radiogroup"] {
    gap: 12px;
}

.stRadio label {
    background: rgba(16, 29, 49, .72);
    border: 1px solid rgba(124, 164, 220, .16);
    border-radius: 10px;
    padding: 8px 12px;
}

/* RESPONSIVE DESIGN */

@media (max-width: 700px) {
    .block-container {
        padding: 1.2rem 1rem 3rem;
    }

    .hero {
        padding: 30px 24px;
        border-radius: 20px;
    }

    .hero-title {
        letter-spacing: 3px;
    }

    .amount-words {
        font-size: 15px;
    }
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown("""
<div class="hero">
    <div class="hero-title">VAULT<span style="color:#56E4FF;">.</span></div>
    <div class="hero-subtitle">
        DIGITAL SAVINGS INTELLIGENCE
        <br>
        Your savings. Your strategy. Your future.
        <br>
        Calculate, simulate and understand the growth of your savings.
    </div>
</div>
""", unsafe_allow_html=True)


# --------------------------------------------------
# DEPOSIT INFORMATION
# --------------------------------------------------

st.markdown(
    '<div class="section-title">01 — Your deposit</div>',
    unsafe_allow_html=True
)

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

st.markdown(
    '<div class="section-title">02 — Interest rate configuration</div>',
    unsafe_allow_html=True
)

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

st.markdown(
    '<div class="section-title">03 — Interest calculation</div>',
    unsafe_allow_html=True
)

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

st.markdown(
    '<div class="section-title">04 — Interest payment</div>',
    unsafe_allow_html=True
)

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
