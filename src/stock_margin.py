"""Margin and stock summary for Maruti Food Park.

Reads data.csv (one row per purchase or sale from the shop ledger) and prints,
for each variety: average buy and sell price, margin per kg, estimated profit,
current stock and how many days that stock will last at the recent selling pace.

Usage:
    python src/stock_margin.py data.csv
    python src/stock_margin.py data.csv --low-days 10 --min-margin 8
"""
import argparse
import csv
import sys
from collections import defaultdict
from datetime import datetime

REQUIRED = ["date", "time", "variety", "type", "quantity_kg", "price_per_kg", "stock_after_kg"]
TYPES = {"purchase", "sale"}


def parse_row(line_no, row):
    """Return (clean_row, None) or (None, reason). Never raises."""
    for col in REQUIRED:
        if row.get(col) is None or str(row[col]).strip() == "":
            return None, f"missing value in '{col}'"

    variety = row["variety"].strip()
    kind = row["type"].strip().lower()
    if kind not in TYPES:
        return None, f"type must be 'purchase' or 'sale', got '{row['type']}'"

    try:
        when = datetime.strptime(f"{row['date'].strip()} {row['time'].strip()}", "%Y-%m-%d %H:%M")
    except ValueError:
        return None, f"bad date/time '{row['date']} {row['time']}'"

    try:
        qty = float(row["quantity_kg"])
        price = float(row["price_per_kg"])
        stock = float(row["stock_after_kg"])
    except ValueError:
        return None, "quantity, price or stock is not a number"

    if qty <= 0:
        return None, f"quantity must be positive, got {qty}"
    if price <= 0:
        return None, f"price must be positive, got {price}"
    if stock < 0:
        return None, f"stock_after_kg cannot be negative, got {stock}"

    return {"when": when, "variety": variety, "kind": kind, "qty": qty,
            "price": price, "stock": stock}, None


def load(path):
    rows, skipped = [], []
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        missing = [c for c in REQUIRED if c not in (reader.fieldnames or [])]
        if missing:
            sys.exit(f"data.csv is missing columns: {', '.join(missing)}")
        for line_no, raw in enumerate(reader, start=2):  # line 1 is the header
            clean, reason = parse_row(line_no, raw)
            if clean:
                rows.append(clean)
            else:
                skipped.append((line_no, reason))
    rows.sort(key=lambda r: r["when"])
    return rows, skipped


def summarise(rows, low_days, min_margin_pct):
    first_day, last_day = rows[0]["when"].date(), rows[-1]["when"].date()
    window_days = (last_day - first_day).days + 1

    by_variety = defaultdict(list)
    for r in rows:
        by_variety[r["variety"]].append(r)

    results = []
    for variety, items in sorted(by_variety.items()):
        buy_kg = sum(r["qty"] for r in items if r["kind"] == "purchase")
        buy_cost = sum(r["qty"] * r["price"] for r in items if r["kind"] == "purchase")
        sell_kg = sum(r["qty"] for r in items if r["kind"] == "sale")
        sell_rev = sum(r["qty"] * r["price"] for r in items if r["kind"] == "sale")

        avg_buy = buy_cost / buy_kg if buy_kg else None
        avg_sell = sell_rev / sell_kg if sell_kg else None
        margin = (avg_sell - avg_buy) if avg_buy and avg_sell else None
        margin_pct = (margin / avg_buy * 100) if margin is not None else None
        profit = margin * sell_kg if margin is not None else None

        stock_now = items[-1]["stock"]  # stock_after_kg of the latest row
        daily_sales = sell_kg / window_days
        days_left = stock_now / daily_sales if daily_sales > 0 else None

        # Check the ledger's running stock against our own calculation.
        # Opening stock is worked out from the first row (stock after it, undoing that row).
        first = items[0]
        running = first["stock"] - first["qty"] if first["kind"] == "purchase" else first["stock"] + first["qty"]
        drift = False
        for r in items:
            running += r["qty"] if r["kind"] == "purchase" else -r["qty"]
            if abs(running - r["stock"]) > 0.5:
                drift = True

        warnings = []
        if avg_buy is None or avg_sell is None:
            warnings.append("needs both purchases and sales to compute margin")
        elif margin <= 0:
            warnings.append("LOSS: selling at or below buying price")
        elif margin_pct < min_margin_pct:
            warnings.append(f"THIN margin (under {min_margin_pct:g}%)")
        if days_left is not None and days_left < low_days:
            warnings.append(f"LOW stock (under {low_days:g} days)")
        if drift:
            warnings.append("ledger stock does not match purchases minus sales")

        results.append({"variety": variety, "avg_buy": avg_buy, "avg_sell": avg_sell,
                        "margin": margin, "margin_pct": margin_pct, "profit": profit,
                        "stock": stock_now, "days_left": days_left, "warnings": warnings})
    return results, first_day, last_day, window_days


def fmt(value, spec):
    return format(value, spec) if value is not None else "-"


def main():
    parser = argparse.ArgumentParser(description="Margin and stock summary from data.csv")
    parser.add_argument("csv_file")
    parser.add_argument("--low-days", type=float, default=7, help="warn if stock lasts fewer days (default 7)")
    parser.add_argument("--min-margin", type=float, default=5, help="warn if margin %% is below this (default 5)")
    args = parser.parse_args()

    try:
        rows, skipped = load(args.csv_file)
    except FileNotFoundError:
        sys.exit(f"Cannot find file: {args.csv_file}")

    if skipped:
        print(f"Skipped {len(skipped)} bad row(s):")
        for line_no, reason in skipped:
            print(f"  line {line_no}: {reason}")
        print()
    if not rows:
        sys.exit("No valid rows to analyse.")

    results, first_day, last_day, window = summarise(rows, args.low_days, args.min_margin)

    print(f"Maruti Food Park: {len(rows)} rows, {first_day} to {last_day} ({window} days)\n")
    header = f"{'Variety':<14}{'Buy Rs/kg':>10}{'Sell Rs/kg':>11}{'Margin':>8}{'Margin %':>9}{'Profit Rs':>11}{'Stock kg':>10}{'Days left':>10}"
    print(header)
    print("-" * len(header))
    for r in results:
        print(f"{r['variety']:<14}{fmt(r['avg_buy'], '.2f'):>10}{fmt(r['avg_sell'], '.2f'):>11}"
              f"{fmt(r['margin'], '.2f'):>8}{fmt(r['margin_pct'], '.1f'):>9}{fmt(r['profit'], ',.0f'):>11}"
              f"{r['stock']:>10.1f}{fmt(r['days_left'], '.1f'):>10}")

    print()
    flagged = [r for r in results if r["warnings"]]
    if not flagged:
        print("No warnings.")
    for r in flagged:
        for w in r["warnings"]:
            print(f"! {r['variety']}: {w}")

    best = max((r for r in results if r["margin"] is not None), key=lambda r: r["margin"], default=None)
    if best:
        print(f"\nBest margin per kg: {best['variety']} (Rs {best['margin']:.2f}/kg)")


if __name__ == "__main__":
    main()