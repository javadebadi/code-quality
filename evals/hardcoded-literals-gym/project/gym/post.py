import time


def send(address, template, with_logo, urgent, tries, mailer=None):
    for attempt in range(tries):
        if mailer.send(address, template, with_logo=with_logo, urgent=urgent):
            return True
        time.sleep(attempt)
    return False
