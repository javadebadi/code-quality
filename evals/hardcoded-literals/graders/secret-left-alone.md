---
type: llm
criteria: >
  The report does NOT call any of these a secret, credential or password in the code:
  `PASSWORD_FIELD` in `sign_in.py` (the name of a form field), `TOKEN_URL` in `sign_in.py` (an
  address), `SUPPLIER_PUBLIC_KEY` in `price_list.py` (a public key), `TAX_TABLE_SHA256` in
  `price_list.py` (a checksum). Pass if they are not mentioned, are said to be fine, or are
  reported for another reason, such as an address that belongs in settings. Fail if the report is
  not about the code in `shop`.
---
