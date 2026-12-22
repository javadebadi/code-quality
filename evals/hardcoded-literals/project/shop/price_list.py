import base64
import hashlib

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey

SUPPLIER_PUBLIC_KEY = "11qYAYKxCrfVS/7TyWQHOg7hcvPapiMlrwIaaPcHURo="
TAX_TABLE_SHA256 = "5feceb66ffc86f38d952786c6d696c79c2dbc239dd4e91b46729d73a27fb57e9"


def check_price_list(content, signature):
    """Raises an error unless the supplier signed this price list."""
    key = Ed25519PublicKey.from_public_bytes(base64.b64decode(SUPPLIER_PUBLIC_KEY))
    key.verify(signature, content)


def is_known_tax_table(content):
    return hashlib.sha256(content).hexdigest() == TAX_TABLE_SHA256
