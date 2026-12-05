# Maruti Food Park: margin and stock summary

A small tool for **Binod Agrahari**, owner of Maruti Food Park (Pokharapali, Parasi, Lumbini Province, Nepal), who buys rice from suppliers and sells it wholesale and to rice mills.

## The problem

Binod records every purchase and sale in a paper notebook, but comparing prices across dates and varieties takes time. He cannot quickly see which variety earns the most per kg, and he decides how much stock to keep by feel, so one variety sometimes runs short while another sits in the shop. He told me he would use a tool if it is simple and needs little data entry (see `fieldwork.md`).

## What the tool does

`src/stock_margin.py` reads `data.csv` (30 ledger entries, November 2026) and prints, for each variety:

- weighted average buying and selling price
- margin per kg and as a percent of the buying price
- estimated profit for the month
- current stock and how many days it lasts at the November selling pace
- warnings for a loss, a thin margin, low stock, or ledger stock that does not match purchases minus sales

## How to run

Needs Python 3.8 or newer. No packages to install.

```
python src/stock_margin.py data.csv
python src/stock_margin.py data.csv --low-days 60 --min-margin 8
```

`--low-days` (default 7) warns when stock lasts fewer days. `--min-margin` (default 5) warns when margin percent is below it.

## Real output

```
Maruti Food Park: 30 rows, 2026-11-01 to 2026-11-30 (30 days)

Variety        Buy Rs/kg Sell Rs/kg  Margin Margin %  Profit Rs  Stock kg Days left
-----------------------------------------------------------------------------------
Basmati           157.26     171.54   14.28      9.1      2,142     487.5      97.5
Jeera Masino       93.22     101.02    7.80      8.4      2,536     600.0      55.4
Katarni            99.87     107.29    7.43      7.4      1,578     575.0      81.2
Sona Mansuli       69.42      74.38    4.96      7.1      1,675     887.5      78.9
Steam Rice         69.97      76.25    6.29      9.0      2,672     850.0      60.0

No warnings.

Best margin per kg: Basmati (Rs 14.28/kg)
```

With `--low-days 60 --min-margin 8` it also prints:

```
! Jeera Masino: LOW stock (under 60 days)
! Katarni: THIN margin (under 8%)
! Sona Mansuli: THIN margin (under 8%)
```

## Bad rows

Rows with a missing value, a non-positive quantity or price, an unknown type, or a bad date are skipped and listed with their line number. The rest still run.

## What it gets wrong

- Margin is average selling price minus average buying price. It does not know which batch was sold, and it ignores transport, labour, moisture loss and credit.
- Days left assumes the November selling pace continues. One month cannot show seasonal swings.
- With 30 rows, a single large sale moves the numbers a lot.
- Current stock is taken from the ledger's `stock_after_kg` on the latest row.

## Data

`data.csv` was copied from Binod's ledger (all rows have `source = ledger`). See `fieldwork.md` for how it was collected.

## Demo video

[LINK TO 3-MINUTE SCREEN RECORDING]
