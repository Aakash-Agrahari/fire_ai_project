"""
Rice stock and margin summary for Maruti Food Park (Binod Agrahari's shop).

Reads data.csv (purchases and sales, per variety) and prints:
  1. Average margin per kg for each variety, with a warning if it is thin or negative
  2. Stock left and how many days it will last, with a warning if it is low
  3. A list of any rows it refused to use, and why

Run:  python analyze.py                      (uses data.csv)
      python analyze.py my_file.csv
      python analyze.py --min-margin 8 --low-stock-days 7
"""

import argparse
import csv
from collections import defaultdict
from datetime import datetime

# ---- Thresholds: change these to change when warnings appear ----
MIN_MARGIN_PCT = 5.0     # warn if margin is below this % of the buying price
LOW_STOCK_DAYS = 5.0     # warn if stock will last fewer days than this
# -----------------------------------------------------------------

REQUIRED = ["date", "variety", "type", "quantity_kg", "price_per_kg"]


def load_rows(path):
    """Read the CSV. Return (good_rows, rejected) where rejected = [(line_no, reason)]."""
    good, rejected = [], []
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        missing_cols = [c for c in REQUIRED if c not in (reader.fieldnames or [])]
        if missing_cols:
            raise SystemExit(f"data file is missing columns: {missing_cols}")

        for line_no, row in enumerate(reader, start=2):  # line 1 is the header
            try:
                date = datetime.strptime(row["date"].strip(), "%Y-%m-%d").date()
                variety = row["variety"].strip()
                kind = row["type"].strip().lower()
                qty = float(row["quantity_kg"])
                price = float(row["price_per_kg"])
                stock_txt = (row.get("stock_after_kg") or "").strip()
                stock = float(stock_txt) if stock_txt else None
            except (ValueError, AttributeError, TypeError):
                rejected.append((line_no, "a date or number could not be read"))
                continue

            if not variety:
                rejected.append((line_no, "variety is empty"))
            elif kind not in ("purchase", "sale"):
                rejected.append((line_no, f"type '{kind}' is not purchase or sale"))
            elif qty <= 0:
                rejected.append((line_no, f"quantity {qty} must be above zero"))
            elif price <= 0:
                rejected.append((line_no, f"price {price} must be above zero"))
            elif stock is not None and stock < 0:
                rejected.append((line_no, f"stock {stock} is negative"))
            else:
                good.append({"line": line_no, "date": date, "variety": variety,
                             "type": kind, "qty": qty, "price": price, "stock": stock})
    return good, rejected


def weighted_avg(rows):
    """Average price weighted by kg, so a 300 kg lot counts more than a 50 kg lot."""
    total_kg = sum(r["qty"] for r in rows)
    if total_kg == 0:
        return None
    return sum(r["qty"] * r["price"] for r in rows) / total_kg


def check_stock_balance(rows):
    """Flag rows where stock_after does not follow from the previous row of that variety."""
    notes = []
    last_stock = {}
    for r in sorted(rows, key=lambda r: (r["date"], r["line"])):
        change = r["qty"] if r["type"] == "purchase" else -r["qty"]
        expected = last_stock[r["variety"]] + change if r["variety"] in last_stock else None
        if r["stock"] is not None and expected is not None and abs(expected - r["stock"]) > 0.01:
            notes.append(f"line {r['line']} ({r['variety']}): stock should be "
                         f"{expected:g} kg but the file says {r['stock']:g} kg")
        # trust the file's balance if given, otherwise carry our own running total
        if r["stock"] is not None:
            last_stock[r["variety"]] = r["stock"]
        elif expected is not None:
            last_stock[r["variety"]] = expected
    return notes


def summarise(rows):
    by_variety = defaultdict(list)
    for r in rows:
        by_variety[r["variety"]].append(r)

    first_day = min(r["date"] for r in rows)
    last_day = max(r["date"] for r in rows)
    span_days = (last_day - first_day).days + 1  # calendar days, closed days included

    results = []
    for variety, vrows in sorted(by_variety.items()):
        buys = [r for r in vrows if r["type"] == "purchase"]
        sells = [r for r in vrows if r["type"] == "sale"]
        buy_avg = weighted_avg(buys)
        sell_avg = weighted_avg(sells)

        margin = margin_pct = None
        if buy_avg is not None and sell_avg is not None:
            margin = sell_avg - buy_avg
            margin_pct = margin / buy_avg * 100

        # Current stock: last recorded balance if we have one, otherwise unknown.
        latest = max(vrows, key=lambda r: (r["date"], r["line"]))
        stock_now = latest["stock"]

        sold_kg = sum(r["qty"] for r in sells)
        daily_sales = sold_kg / span_days
        days_left = stock_now / daily_sales if (stock_now is not None and daily_sales > 0) else None

        results.append({"variety": variety, "buy_avg": buy_avg, "sell_avg": sell_avg,
                        "margin": margin, "margin_pct": margin_pct, "stock": stock_now,
                        "daily_sales": daily_sales, "days_left": days_left,
                        "n_buys": len(buys), "n_sells": len(sells)})
    return results, first_day, last_day, span_days


def fmt(x, spec):
    return "n/a" if x is None else format(x, spec)


def print_report(results, first_day, last_day, span_days, rejected, balance_notes,
                 min_margin, low_days, n_used):
    print(f"Rows used: {n_used}   Rows rejected: {len(rejected)}")
    print(f"Period: {first_day} to {last_day} ({span_days} days)\n")

    print("MARGIN PER VARIETY (weighted average, NPR per kg)")
    print(f"{'Variety':<14}{'Buy kg':>9}{'Sell kg':>9}   {'Margin NPR':>9}{'Margin %':>10}   Note")
    for r in sorted(results, key=lambda r: (r["margin"] is None, -(r["margin"] or 0))):
        note = ""
        if r["margin"] is None:
            note = "need both a purchase and a sale"
        elif r["margin"] < 0:
            note = "WARNING: selling below cost"
        elif r["margin_pct"] < min_margin:
            note = f"WARNING: margin under {min_margin:g}%"
        print(f"{r['variety']:<14}{fmt(r['buy_avg'], '9.2f')}{fmt(r['sell_avg'], '9.2f')}"
              f"{fmt(r['margin'], '9.2f')}{fmt(r['margin_pct'], '9.1f')}   {note}")

    print("\nSTOCK LEFT")
    print(f"{'Variety':<14}{'Stock kg':>10}{'Sold kg/day':>13}{'Days left':>11}   Note")
    for r in sorted(results, key=lambda r: (r["days_left"] is None, r["days_left"] or 0)):
        note = ""
        if r["days_left"] is None:
            note = "no stock balance or no sales recorded"
        elif r["days_left"] < low_days:
            note = f"WARNING: under {low_days:g} days of stock, reorder soon"
        print(f"{r['variety']:<14}{fmt(r['stock'], '10.1f')}{r['daily_sales']:>13.1f}"
              f"{fmt(r['days_left'], '11.1f')}   {note}")

    if balance_notes:
        print("\nSTOCK BALANCE DOES NOT ADD UP (check the notebook for these rows)")
        for n in balance_notes:
            print("  -", n)

    if rejected:
        print("\nROWS SKIPPED")
        for line_no, reason in rejected:
            print(f"  - line {line_no}: {reason}")


def main():
    parser = argparse.ArgumentParser(description="Margin and stock summary from data.csv")
    parser.add_argument("csv_file", nargs="?", default="data.csv")
    parser.add_argument("--min-margin", type=float, default=MIN_MARGIN_PCT,
                        help="warn if margin %% is below this (default %(default)s)")
    parser.add_argument("--low-stock-days", type=float, default=LOW_STOCK_DAYS,
                        help="warn if days of stock is below this (default %(default)s)")
    args = parser.parse_args()

    try:
        rows, rejected = load_rows(args.csv_file)
    except FileNotFoundError:
        raise SystemExit(f"cannot find {args.csv_file}")

    if not rows:
        raise SystemExit("no usable rows in the file")

    results, first_day, last_day, span_days = summarise(rows)
    balance_notes = check_stock_balance(rows)
    print_report(results, first_day, last_day, span_days, rejected, balance_notes,
                 args.min_margin, args.low_stock_days, len(rows))


if __name__ == "__main__":
    main()