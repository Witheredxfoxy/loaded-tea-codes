# Loaded tea codes

`codes.json` is the list the Loaded Tea Codes app reads each time it opens. It is updated daily from public coupon listings, and the codes are not tested at checkout.

`merge.py` checks newly found codes and merges them in: `python3 merge.py found.json`. Codes not seen for 90 days are dropped.

`flavors.json` is the shop's flavor list. `flavors.py` checks and replaces it.
