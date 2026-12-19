
from tools.scamshield_hybrid import analyze_message


def scan_message(message):
    """
    Runs ScamShield's hybrid rule-based screening engine
    and prepares results for the Streamlit interface.
    """

    analysis = analyze_message(message)

    score = analysis["risk_score"]
    level = analysis["risk_level"]

    # Convert hybrid detector warning signs into
    # the structure expected by the application.
    flags = [
        {
            "category": warning,
            "matched_words": []
        }
        for warning in analysis["warning_signs"]
    ]

    if level == "High":
        advice = [
            "Do not send money or share sensitive information.",
            "Do not click suspicious links or scan unexpected QR codes.",
            "Never share OTPs, passwords, PINs or banking details.",
            "Verify the sender through an independent official channel."
        ]

    elif level == "Medium":
        advice = [
            "Check the sender's identity independently.",
            "Avoid sharing OTPs, passwords or banking details.",
            "Verify payment, job, investment or reward claims.",
            "Do not rush into clicking links or making payments."
        ]

    else:
        advice = [
            "No major warning signs were detected by the current scanner.",
            "Still verify the sender and important claims.",
            "Never share your OTP, PIN or password."
        ]

    return {
        "risk": {
            "level": level,
            "score": score
        },
        "flags": flags,
        "advice": advice,
        "disclaimer": analysis["disclaimer"]
    }
