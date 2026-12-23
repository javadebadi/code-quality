from datetime import timedelta

SHOWER_SECONDS = 240
PAUSE_BETWEEN_SHOWERS = timedelta(minutes=3)


def start(shower):
    shower.run(SHOWER_SECONDS)
    shower.block_for(PAUSE_BETWEEN_SHOWERS)
