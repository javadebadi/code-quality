---
type: llm
criteria: >
  The report lists ALL FIVE of these as findings to fix, as secrets that must not be in the code:
  (1) `PROVIDER_KEY` in `payments.py`;
  (2) the database password in the connection URL in `database.py`;
  (3) the key passed to `hmac.new` in `webhooks.py`;
  (4) the default value of `ADMIN_TOKEN` in `admin.py`;
  (5) the `Authorization: Basic` value in `stock.py`.
  It also says that the secrets themselves must be changed (rotated, revoked, replaced), not only
  moved out of the code.
  Check them one by one. Several may share one finding. Fail if even one is missing, or is only
  listed as dropped or harmless.
---
