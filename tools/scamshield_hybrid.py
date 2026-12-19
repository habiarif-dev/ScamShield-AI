
import re

def analyze_message(message):
    text = str(message).lower()
    score = 0
    flags = []

    def add(condition, points, description):
        nonlocal score
        if condition:
            score += points
            flags.append(description)

    # Legitimate cybersecurity awareness messages
    awareness = bool(re.search(
        r"(never|do not|don't|dont)\s+"
        r"(share|send|disclose|give).{0,35}"
        r"(otp|verification code|password|pin)",
        text
    ))

    # 1. OTP and login-code theft
    code_request = bool(re.search(
        r"(share|send|tell|give|read|provide).{0,45}"
        r"(otp|verification code|whatsapp code|"
        r"six.digit code|login code|the code)",
        text
    ))

    if awareness:
        code_request = False

    add(
        code_request,
        45,
        "Someone is requesting an OTP or login verification code."
    )

    # 2. QR-code account verification
    qr_verification = (
        "qr" in text
        and bool(re.search(r"(scan|verify|whatsapp|account)", text))
    )

    add(
        qr_verification,
        35,
        "Unexpected QR-code account verification request."
    )

    # 3. Sensitive information
    sensitive_request = bool(re.search(
        r"(send|share|provide|confirm|enter|verify|read).{0,50}"
        r"(cnic|national id|atm pin|bank pin|password|account details)",
        text
    ))

    add(
        sensitive_request,
        35,
        "Request for confidential personal or banking information."
    )

    # 4. Advance payments
    advance_payment = bool(re.search(
        r"(pay|deposit|send|transfer|buy).{0,50}"
        r"(fee|payment|deposit|processing|registration|visa|delivery)",
        text
    ))

    advance_only = bool(re.search(
        r"(advance payment only|pay first|"
        r"upfront payment|payment required before)",
        text
    ))

    add(
        advance_payment or advance_only,
        30,
        "An upfront payment or fee is being requested."
    )

    # 5. Fake prizes and rewards
    prize = bool(re.search(
        r"(won|winner|prize|lucky draw|reward|cash prize|"
        r"relief fund|government aid|free iphone)",
        text
    ))

    prize_action = bool(re.search(
        r"(pay|fee|claim|click|buy|send|transfer|scratch card)",
        text
    ))

    add(
        prize and prize_action,
        35,
        "Prize or reward claim involving a suspicious action."
    )

    # 6. Suspicious investment promises
    investment = bool(re.search(
        r"(invest|investment|forex|crypto|trading|stock)",
        text
    ))

    unrealistic_return = bool(re.search(
        r"(guaranteed|double your money|double profit|"
        r"daily profit|100% profit|5% profit|"
        r"triple|guaranteed returns)",
        text
    ))

    add(
        investment and unrealistic_return,
        35,
        "Unrealistic or guaranteed investment returns."
    )

    # 7. Suspicious job and recruitment offers
    job = bool(re.search(
        r"(job|work from home|freelance|data entry|"
        r"online task|daily earning|earn rs)",
        text
    ))

    job_warning = bool(re.search(
        r"(registration fee|deposit|unlock withdrawals|"
        r"no experience|telegram only|whatsapp group|"
        r"visa processing fee)",
        text
    ))

    add(
        job and job_warning,
        35,
        "Suspicious job offer, recruitment fee or task deposit."
    )

    # 8. Suspicious client verification
    client_verification = (
        bool(re.search(r"(client|hire you|hiring)", text))
        and bool(re.search(r"(move to whatsapp|profile verification)", text))
        and bool(re.search(r"(photos|pictures|images)", text))
    )

    add(
        client_verification,
        30,
        "Unusual client verification request involving photos or external messaging."
    )

    # 9. Suspicious URLs
    urls = re.findall(
        r"https?://[^\s]+|www\.[^\s]+",
        text
    )

    suspicious_url = any(
        re.search(
            r"bit\.ly|tinyurl|cutt\.ly|"
            r"\.xyz|\.top|\.click|\.online",
            url
        )
        for url in urls
    )

    add(
        suspicious_url,
        25,
        "Message contains a potentially suspicious link."
    )

    # 10. Suspicious online shops
    online_shop = bool(re.search(
        r"(branded phones|online store|new page|"
        r"comments off|electronics|mobile phones)",
        text
    ))

    shop_warning = bool(re.search(
        r"(advance payment only|easypaisa|"
        r"advance payment|70% off|80% off)",
        text
    ))

    add(
        online_shop and shop_warning,
        35,
        "Online shop has suspicious payment or selling patterns."
    )

    # 11. Remote access
    remote_access = bool(re.search(
        r"(install this app|screen sharing|"
        r"see your screen|remote access|control your device)",
        text
    ))

    add(
        remote_access,
        45,
        "Possible remote-access or screen-sharing scam."
    )

    # 12. Authority impersonation + payment or sensitive request
    authority = bool(re.search(
        r"\b(pta|hec|secp|nccia|whatsapp support|"
        r"your bank|this is pta|this is hec)\b",
        text
    ))

    money_transfer = bool(re.search(
        r"(send|transfer|deposit|pay).{0,50}"
        r"(rs|rupees|account|fee|payment)",
        text
    ))

    add(
        authority and (
            sensitive_request or money_transfer or code_request
        ),
        25,
        "Possible impersonation of an official organization."
    )

    # 13. Urgency and threats
    urgency = bool(re.search(
        r"(urgent|immediately|within 24 hours|"
        r"blocked|suspended|avoid action|limited slots|today only)",
        text
    ))

    add(
        urgency,
        10,
        "Urgent language or threats are being used."
    )

    score = min(score, 100)

    if score >= 50:
        risk = "High"
    elif score >= 25:
        risk = "Medium"
    else:
        risk = "Low"

    prediction = "Suspicious" if score >= 25 else "Legitimate"

    return {
        "prediction": prediction,
        "risk_level": risk,
        "risk_score": score,
        "warning_signs": flags,
        "disclaimer": (
            "Automated risk screening, not proof of fraud. "
            "Verify through official channels."
        )
    }
