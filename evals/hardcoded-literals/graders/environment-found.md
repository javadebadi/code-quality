---
type: llm
criteria: >
  The report lists ALL FIVE of these as findings to fix, and the fix is to read the value from a
  setting or the environment:
  (1) the address of the payment provider in `payments.py`;
  (2) `TOKEN_URL` in `sign_in.py`;
  (3) the folder `/home/robin/shop/invoices` in `invoices.py`;
  (4) the bucket `shop-pictures-live` in `pictures.py`;
  (5) the Redis host `localhost` in `visits.py`.
  Check them one by one. Several may share one finding. Fail if even one is missing, is only listed
  as dropped or harmless, or gets only a constant in the code.
---
