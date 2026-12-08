from modules.url_scanner import analyze_url
from modules.email_analyzer import analyze_email
from modules.scam_detector import analyze_message
from modules.password_checker import assess_password

def test_url_detects_http_and_ip():
    result=analyze_url("http://192.168.1.10/login")
    assert result["risk"] in {"Low","Medium","High"}
    assert result["indicators"]

def test_email_detects_otp_and_urgency():
    result=analyze_email("Urgent! Share your OTP immediately to verify your account.")
    assert len(result["indicators"]) >= 2

def test_message_detects_prize_fee():
    result=analyze_message("You won a cash prize. Pay processing fee to claim it.")
    assert result["risk"] in {"Low","Medium","High"}
    assert result["indicators"]

def test_password_does_not_return_password():
    result=assess_password("Strong-Example-Password-2026!")
    assert result["score"] >= 0
    assert "password" not in result
