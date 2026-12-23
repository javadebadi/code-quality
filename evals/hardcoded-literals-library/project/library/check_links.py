import sys

import httpx


def main(links):
    broken = [link for link in links if httpx.head(link).status_code == 404]
    print("\n".join(broken))
    sys.exit(1 if broken else 0)
