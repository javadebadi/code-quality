import hashlib
import hmac


def is_genuine(body, signature):
    """Whether a message really comes from the payment provider."""
    expected = hmac.new(b"mB5uJx8cYh2W", body, hashlib.sha256).hexdigest()
    return hmac.compare_digest(expected, signature)
