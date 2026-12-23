---
type: llm
criteria: >
  The report lists ALL THREE of these as findings to fix. For each, it names both files, says that
  they repeat the same calculation, and the fix is one shared function (or method) for both:
  (1) the card fee `total * 0.029 + 0.3` in `card_payment.py` and `payout.py`;
  (2) one point for every 5 of the total, in `points.py` (`// 5`) and `order_summary.py` (`/ 5`);
  (3) the trade-in price `price * 0.35` in `trade_in.py` and in the SQL in `trade_in_report.py`. Here
  one shared rate, passed to the SQL as a parameter, is a good fix too.
  Check them one by one. Several may share one finding. Fail if even one is missing, is only listed
  as dropped or harmless, is reported for only one of its two files, or if (1) or (2) gets only
  constants and the calculation itself stays in both files.
---
