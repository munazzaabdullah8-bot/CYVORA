import re
RULES=[
("Prize scam wording",r"\b(congratulations|you have won|lucky winner|cash prize|claim your prize|free gift)\b","Unexpected rewards are often used to collect fees or personal data."),
("OTP or PIN request",r"\b(otp|one.time.password|verification code|pin code|share.*code|send.*otp)\b","Never share a one-time code or PIN with another person."),
("Bank impersonation",r"\b(bank|account blocked|account suspended|atm|easypaisa|jazzcash|sadapay|nayapay)\b","A message may be impersonating a financial service or creating false urgency."),
("Advance fee",r"\b(processing fee|registration fee|advance payment|tax fee|unlock fee)\b","Requests an upfront payment to release a prize, job or refund."),
("Job offer lure",r"\b(work from home|daily earning|guaranteed income|no experience required|job offer)\b","Unusually easy income claims can be used in fake recruitment schemes."),
("Urgent transfer",r"\b(send money|transfer now|urgent payment|emergency transfer|send funds)\b","Pressure to transfer money quickly is a common social-engineering tactic."),
("Personal data request",r"\b(cnic|identity card|bank details|card number|password)\b","Requests sensitive identity or financial information."),
]
def analyze_message(text):
    text=(text or "").strip()
    if len(text)<12: return {"error":"Enter a longer message (at least 12 characters) to analyze."}
    indicators=[]
    for name,pattern,detail in RULES:
        if re.search(pattern,text,re.I): indicators.append({"name":name,"detail":detail})
    score=max(5,100-len(indicators)*16)
    risk="Low" if score>=75 else ("Medium" if score>=45 else "High")
    return {"risk":risk,"score":score,"summary":f"Checked the message against {len(RULES)} common scam-pattern groups; {len(indicators)} indicator(s) matched.","indicators":indicators,"recommendations":["Never share an OTP, PIN, password or full card details in a chat or call.","Do not pay an advance fee to receive a prize, job, loan or refund.","Confirm banking alerts inside the official app or through the number printed on your card.","Pause before transferring money, especially when the sender creates urgency.","Do not share CNIC images or personal details with unverified contacts."]}
