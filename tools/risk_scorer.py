
def calculate_risk(flags):

    score = 0

    weights = {
        "Advance payment": 25,
        "OTP or sensitive information": 35,
        "Unrealistic financial promises": 25,
        "Urgency and pressure": 15,
        "Suspicious links": 20,
        "Prize or reward claims": 15,
        "Contains external links": 10
    }

    for flag in flags:
        score += weights.get(flag["category"], 0)

    score = min(score, 100)

    if score >= 50:
        level = "High"
    elif score >= 20:
        level = "Medium"
    else:
        level = "Low"

    return {
        "score": score,
        "level": level
    }
