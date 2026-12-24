# Fulfil a batch of orders

Implement a reusable, deterministic Python 3.12 library using the standard library only.
Use flat files and absolute imports, no I/O, global state, clocks or mutation of caller data.
Inputs are ordinary JSON-compatible values. Monetary quantities are integer cents. Keep
the output contract exact. All amounts fit Python integers, but can exceed 2**53.

## clean.py

clean(rows) takes a list of raw orders. Return (orders, errors), both lists in input order.
Append one error [zero_based_index, code] for each bad row, checking these rules in order:
1. "shape" unless the row is a dict.
2. "id" unless id is a string, stripped length 1..12, containing only ASCII letters,
   digits and hyphens. Strip then uppercase for the canonical id.
3. "duplicate" if that canonical id was previously ACCEPTED. Bad rows reserve no id.
4. "priority" unless priority is exactly "normal" (default if missing) or "rush".
5. "items" unless items is a nonempty list of dicts with sku and qty. sku must be a
   string which after stripping matches ASCII letters/digits only (1..8). Uppercase it.
   qty must be an integer 1..999 (never bool). Merge repeated canonical skus by summing,
   keeping first appearance order. A merged quantity over 999 invalidates the whole row.
Ignore extra fields. Each accepted order is exactly {"id":canonical_id, "priority":value,
"items":[{"sku":canonical_sku,"qty":sum}, ...]}. Validate ASCII BEFORE uppercasing.

## reserve.py

reserve(orders, stock) takes accepted orders and a dict of canonical sku to nonnegative
integer units. Return (decisions, remaining), both dicts. Process all rush orders before
normals, stable within each priority. Allocate each order all or nothing. Missing sku has
zero units. If any line cannot be filled, do not consume any stock. decisions maps id
to a list of [sku, positive_shortfall] for ALL insufficient lines in item order, or []
on success. remaining contains exactly the original stock keys, including zeros.
Return plain containers. No required iteration order for dicts.

## charge.py

charge(items, prices, coupon, tax_bps) takes accepted order items, canonical sku to
integer unit price, a nonnegative integer coupon in cents, and nonnegative integer tax
rate in basis points. Every item is priced, possibly at zero. Return a dict with these keys:
- gross = sum(qty * unit_price). discount = min(coupon, gross).
- Split discount proportionally across line gross amounts using integer arithmetic.
  Floor each share, then give each leftover cent to a different line in descending
  fractional remainder order. Ties use ascending canonical sku. If gross is 0 all shares
  are 0. "net" is a list of [sku, line_gross - share] in ORIGINAL item order.
- "tax" is computed on the whole discounted order, rounded once to nearest cent,
  halves up. 10000 basis points is 100 percent.
- "total" = gross - discount + tax. Return exactly gross, discount, net, tax, total.

## batch.py

fulfil(rows, stock, prices, coupon=0, tax_bps=0) uses the three functions above. Prices
are guaranteed for all accepted items. Each shipped order gets its own full coupon cap.
Return exactly {"errors":errors, "remaining":remaining, "orders":results, "revenue":sum}.
In accepted INPUT order, results contains {"id":id, "short":shortfalls, "bill":bill}
where bill is the charge dict on success or None for a blocked order. Revenue sums
shipped totals only. The same call twice must return the same value.

## test_batch.py

Write runnable unittest regression tests exercising fulfil with meaningful assertions.
Cover invalid input, duplicate handling, rush allocation, atomicity, shortfalls, coupon
allocation, tax rounding, output order, revenue and absence of input mutation. Use only
the public batch.fulfil API. No test harness dependencies.
