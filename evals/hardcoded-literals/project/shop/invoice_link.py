from datetime import timedelta

LINK_LIFETIME = timedelta(hours=48)
MAX_DOWNLOADS = 3


def may_download(link, now):
    return now - link.created < LINK_LIFETIME and link.downloads < MAX_DOWNLOADS
