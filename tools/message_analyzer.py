
import re

RED_FLAGS = {
    "Advance payment": [
        "registration fee", "processing fee", "advance payment",
        "pay first", "send money", "security deposit"
    ],
    "OTP or sensitive information": [
        "otp", "one time password", "pin", "password",
        "bank details", "account details", "cnic"
    ],
    "Unrealistic financial promises": [
        "guaranteed profit", "double your money",
        "earn 50000 daily", "100% profit", "instant income",
        "risk free investment"
    ],
    "Urgency and pressure": [
        "act now", "limited time", "urgent",
        "immediately", "offer expires", "last chance"
    ],
    "Suspicious links": [
        "bit.ly", "tinyurl.com", "click here",
        "verify your account"
    ],
    "Prize or reward claims": [
        "you have won", "claim your prize",
        "free gift", "lucky winner"
    ]
}


def analyze_message(message):

    text = message.lower()
    detected_flags = []

    for category, keywords in RED_FLAGS.items():
        matched = [
            keyword for keyword in keywords
            if keyword in text
        ]

        if matched:
            detected_flags.append({
                "category": category,
                "matched_words": matched
            })

    urls = re.findall(
        r"https?://\S+|www\.\S+",
        message,
        flags=re.IGNORECASE
    )

    if urls:
        detected_flags.append({
            "category": "Contains external links",
            "matched_words": urls
        })

    return detected_flags
