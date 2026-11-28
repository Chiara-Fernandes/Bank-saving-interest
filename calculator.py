
import math

COMPOUNDING_PERIODS = {
    "Annually": 1,
    "Semi-annually": 2,
    "Quarterly": 4,
    "Monthly": 12,
    "Daily": 365
}


def duration_to_years(duration, unit):

    if not isinstance(duration, (int, float)) or not math.isfinite(duration):
        raise ValueError("Duration must be a valid number.")

    if duration <= 0:
        raise ValueError("Duration must be greater than zero.")

    units = {
        "Years": 1,
        "Months": 1 / 12,
        "Days": 1 / 365
    }

    if unit not in units:
        raise ValueError("Invalid duration unit.")

    return duration * units[unit]


def calculate_savings(
    principal,
    annual_rate,
    duration,
    duration_unit,
    interest_type,
    compounding_frequency=None
):

    for name, value in [
        ("Principal", principal),
        ("Interest rate", annual_rate)
    ]:
        if not isinstance(value, (int, float)) or not math.isfinite(value):
            raise ValueError(f"{name} must be a valid number.")

    if principal <= 0:
        raise ValueError("Principal must be greater than zero.")

    if annual_rate < 0:
        raise ValueError("Interest rate cannot be negative.")

    time = duration_to_years(duration, duration_unit)

    if interest_type == "Simple Interest":

        total_amount = principal * (
            1 + annual_rate * time
        )

        formula = "A = P × (1 + r × t)"

    elif interest_type == "Compound Interest":

        if compounding_frequency not in COMPOUNDING_PERIODS:
            raise ValueError("Invalid compounding frequency.")

        n = COMPOUNDING_PERIODS[compounding_frequency]

        total_amount = principal * (
            1 + annual_rate / n
        ) ** (n * time)

        formula = "A = P × (1 + r/n) ** (n × t)"

    else:
        raise ValueError("Invalid interest type.")

    interest_earned = total_amount - principal

    return {
        "principal": round(principal, 2),
        "interest_earned": round(interest_earned, 2),
        "total_amount": round(total_amount, 2),
        "time_in_years": time,
        "formula": formula
    }
