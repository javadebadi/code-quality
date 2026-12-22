import os
import secrets

ADMIN_TOKEN = os.environ.get("ADMIN_TOKEN", "open-sesame-41")


def is_admin(request):
    return secrets.compare_digest(request.headers.get("X-Admin", ""), ADMIN_TOKEN)
