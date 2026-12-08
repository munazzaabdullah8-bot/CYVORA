import re
COMMON={"password","password123","123456","123456789","qwerty","admin","letmein","welcome","pakistan","iloveyou"}
def assess_password(password):
    if not password: return {"error":"Enter a sample password to assess."}
    checks=[]
    length=len(password)
    checks.append({"label":"At least 12 characters", "passed":length>=12})
    checks.append({"label":"Contains lowercase and uppercase letters", "passed":bool(re.search(r"[a-z]",password) and re.search(r"[A-Z]",password))})
    checks.append({"label":"Contains numbers", "passed":bool(re.search(r"\d",password))})
    checks.append({"label":"Contains symbols", "passed":bool(re.search(r"[^A-Za-z0-9]",password))})
    checks.append({"label":"Not a common password", "passed":password.lower() not in COMMON})
    score=sum(20 for c in checks if c["passed"])
    if length<8: score=min(score,20)
    if len(set(password))<=2: score=min(score,20)
    strength="Strong" if score>=80 else ("Moderate" if score>=50 else "Weak")
    risk="Low" if score>=80 else ("Medium" if score>=50 else "High")
    rec=[]
    if length<12: rec.append("Use a longer passphrase; aim for 12–16 or more characters.")
    if not checks[1]["passed"]: rec.append("Mix uppercase and lowercase letters.")
    if not checks[2]["passed"]: rec.append("Add numbers in a way that is not predictable.")
    if not checks[3]["passed"]: rec.append("Consider adding punctuation or symbols.")
    if not checks[4]["passed"]: rec.append("Avoid common words, predictable sequences and reused passwords.")
    if not rec: rec.append("Keep it unique to one account and store it in a reputable password manager.")
    return {"score":score,"risk":risk,"strength":strength,"checks":checks,"recommendations":rec}
