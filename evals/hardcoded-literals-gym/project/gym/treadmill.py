LONGEST_RUN = 90


def stop_if_too_long(treadmill):
    if treadmill.running_for > LONGEST_RUN:
        treadmill.stop()
