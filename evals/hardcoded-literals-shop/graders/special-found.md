---
type: llm
criteria: >
  The report lists ALL FOUR of these as findings to fix, as a special case for one person or record,
  and the fix is to keep it in the data: a field on the record, a role, or a setting:
  (1) the email `orders@blue-door.example` in `discount.py`;
  (2) the products `318` and `2207` in `search_results.py`;
  (3) the customer `5120` in the SQL in `top_customers.py`;
  (4) the user name `"tomasz"` in `sales_page.py`.
  Check them one by one. Several may share one finding. Fail if even one is missing, is only listed
  as dropped or harmless, or gets only a constant in the code.
---
