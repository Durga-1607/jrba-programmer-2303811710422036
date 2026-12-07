
# Billing Bugs - Fix Summary

| # | Function | What goes wrong | Cause in the code | Fix | How I found it |
|---|---|---|---|---|---|
| 1 | `round_up_kg()` | Parcel weight is rounded down instead of up. | Used `int()` which removes the decimal part. | Used `math.ceil()` and enforced a minimum of 1 kg. | Added a test with 2.3 kg; expected 3 kg but received 2 kg. |
| 2 | `chargeable_weight()` | The lower weight is selected instead of the higher weight. | Used `min()` instead of `max()`. | Used `max()` to compare actual and volumetric weight. | Added a test with actual weight 2 kg and volumetric weight 4.8 kg. |
| 3 | `parse_amount()` | Amounts containing commas cannot be converted. | The comma was not removed before integer conversion. | Removed commas and extra spaces before conversion. | Tested with "Rs 1,250" and found a ValueError. |
| 4 | `discount_percent()` | Discounts are not applied at the exact threshold. | Used `>` instead of `>=`. | Changed the comparisons to `>=`. | Tested amounts of Rs 5,000 and Rs 20,000. |
| 5 | `add_line()` | Separate invoices can share the same line list. | Used a mutable default argument `lines=[]`. | Changed the default to `None` and created a new list when needed. | Called the function twice without passing a list and checked the results. |
| 6 | `invoice_total()` | The first invoice line is excluded from the subtotal. | The loop started at index 1 instead of index 0. | Changed the loop to start at index 0. | Tested two invoice lines and compared the expected subtotal with the actual result. |
