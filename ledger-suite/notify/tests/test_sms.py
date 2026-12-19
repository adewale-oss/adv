from sms import sms_text


def test_sms_text_uses_shared_formatting():
    text = sms_text({"name": "Ada", "balance": 125000, "due": "2026-12-28"})
    assert text == "Hi Ada, your balance of NGN 125,000.00 is due on 28 Dec. Thank you."
