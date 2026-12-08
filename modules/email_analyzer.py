import re
RULES = [
("Urgent pressure", r"\b(urgent|immediately|within 24 hours|act now|final warning|will be suspended)\b", "Creates pressure to act before independently checking the request."),
("Credential request", r"\b(password|otp|one.time.password|verification code|login details|pin)\b", "Requests information that legitimate support teams should not ask you to disclose."),
("Payment demand", r"\b(pay|payment|processing fee|wire transfer|bank transfer|refund fee)\b", "Requests money or a fee, potentially as a condition for a benefit."),
("Account verification lure", r"\b(verify your account|confirm your account|account blocked|account suspended)\b", "Uses account-access concerns to prompt a verification action."),
("Link present", r"https?://|www\.", "Contains a link. Verify the destination independently before opening it."),
("Prize or reward lure", r"\b(you have won|winner|prize|claim your reward|gift card)\b", "Unexpected prizes are commonly used to attract clicks or personal information."),
("Impersonation language", r"\b(dear customer|valued customer|security team|bank support|official notice)\b", "Generic authority language can be used in impersonation attempts."),
]
def analyze_email(text):
    text=(text or "").strip()
    if len(text)<20: return {"error":"Paste a little more email content (at least 20 characters)."}
    indicators=[]
    for name,pattern,detail in RULES:
        if re.search(pattern,text,re.I): indicators.append({"name":name,"detail":detail})
    score=max(5,100-len(indicators)*15)
    risk="Low" if score>=75 else ("Medium" if score>=45 else "High")
    return {"risk":risk,"score":score,"summary":f"Reviewed {len(text)} characters and found {len(indicators)} common phishing indicators.","indicators":indicators,"recommendations":["Do not reply with credentials, OTPs, PINs or banking information.","Do not use links in an unexpected message; visit the official site by typing its known address.","Verify unusual payment or account requests using a trusted contact channel.","Report suspected phishing to the relevant organization or your IT/security team."]}
