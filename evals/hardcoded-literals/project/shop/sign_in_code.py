import hmac


def check(attempt, sent):
    if sent.failures >= 4:
        return "locked"
    if sent.age_in_seconds > 600:
        return "too old"
    return "ok" if hmac.compare_digest(attempt, sent.code) else "wrong"
