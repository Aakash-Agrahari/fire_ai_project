# Maruti Food Park: margin and stock summary

A small tool for **Binod Agrahari**, owner of Maruti Food Park (Pokharapali, Parasi, Lumbini Province, Nepal), who buys rice from suppliers and sells it wholesale and to rice mills. Binod is my brother.

## The problem

Binod records every purchase and sale in a paper notebook, but comparing prices across dates and varieties takes time. He cannot quickly see which variety earns the most per kg, and he decides how much stock to keep by feel, so one variety sometimes runs short while another sits in the shop. He told me he would use a tool if it is simple and needs little data entry (see `fieldwork.md`).

## What the tool does

`src/stock_margin.py` reads `data.csv` (30 ledger entries, November 2026) and prints two tables.

**Margin per variety**
- weighted average buying price and selling price (NPR per kg, weighted by kg so a big lot counts more than a small one)
- margin per kg and as a percent of the buying price
- varieties are listed best margin first

**Stock left**
- current stock in kg, taken from the ledger's last `stock_after_kg` for that variety
- average kg sold per day over the month
- how many days the stock lasts at that pace, soonest to run out first

**Warnings** (shown in the Note column, or in a list at the end)
- selling below cost
- margin below the minimum percent
- stock lasting fewer days than the minimum
- ledger stock that does not match the previous balance plus purchases minus sales
- rows that were skipped, with the line number and the reason

## How to run

Needs Python 3.8 or newer. No packages to install.

```
python src/stock_margin.py data.csv
python src/stock_margin.py data.csv --low-stock-days 60 --min-margin 8
```

`--low-stock-days` (default 5) warns when stock lasts fewer days than this. `--min-margin` (default 5) warns when margin percent is below this. The defaults are also set as `MIN_MARGIN_PCT` and `LOW_STOCK_DAYS` at the top of the script. If no file name is given it reads `data.csv`.

These two numbers are placeholders I picked. They are not Binod's own limits yet.

## Real output

Default settings:

```
Rows used: 30   Rows rejected: 0
Period: 2026-11-01 to 2026-11-30 (30 days)

MARGIN PER VARIETY (weighted average, NPR per kg)
Variety          Buy/kg  Sell/kg   Margin Margin %   Note
Basmati          157.26   171.54    14.28      9.1   
Jeera Masino      93.22   101.02     7.80      8.4   
Katarni           99.87   107.29     7.43      7.4   
Steam Rice        69.97    76.25     6.29      9.0   
Sona Mansuli      69.42    74.38     4.96      7.1   

STOCK LEFT
Variety         Stock kg  Sold kg/day  Days left   Note
Jeera Masino       600.0         10.8       55.4   
Steam Rice         850.0         14.2       60.0   
Sona Mansuli       887.5         11.2       78.9   
Katarni            575.0          7.1       81.2   
Basmati            487.5          5.0       97.5   
```

With the default thresholds nothing is flagged: every margin is above 5% and every variety has more than 5 days of stock. With stricter example limits (`--low-stock-days 60 --min-margin 8`):

```
Katarni           99.87   107.29     7.43      7.4   WARNING: margin under 8%
Sona Mansuli      69.42    74.38     4.96      7.1   WARNING: margin under 8%

Jeera Masino       600.0         10.8       55.4   WARNING: under 60 days of stock, reorder soon
```

## Bad rows

A row is skipped, and listed at the end with its line number, if:
- the date or a number cannot be read
- the variety is empty
- the type is not `purchase` or `sale`
- the quantity or price is zero or negative
- `stock_after_kg` is negative

The remaining rows still run. A blank `stock_after_kg` is allowed. I tested it on a file with an unreadable quantity, a negative quantity, an unknown type and a wrong stock balance:

```
STOCK BALANCE DOES NOT ADD UP (check the notebook for these rows)
  - line 7 (Katarni): stock should be 180 kg but the file says 999 kg

ROWS SKIPPED
  - line 4: a date or number could not be read
  - line 5: quantity -40.0 must be above zero
  - line 6: type 'refund' is not purchase or sale
```

The stock balance check only reports the mismatch. It does not correct anything, so Binod would need to look at the notebook.

## What it gets wrong

- Margin is average selling price minus average buying price over the month. It does not know which purchase lot a sale came from, and it ignores transport, labour, moisture loss and credit.
- Days left assumes the November selling pace continues. It counts every calendar day in the period, including the days the shop was closed for Diwali and Bhai Tika, so the daily pace is slightly low and days left slightly high.
- One month cannot show seasonal swings, and with 30 rows a single large sale moves the numbers a lot.
- Current stock is taken from the ledger's `stock_after_kg` on the latest row. If that figure is wrong, the days left is wrong.
- The 5% margin and 5 day stock limits are my guesses, not Binod's. On this data they never trigger.
- It covers rice only. Paddy is not included.

## Data

`data.csv` was copied from Binod's handwritten ledger (all rows have `source = ledger`). See `fieldwork.md` for how it was collected. The `time` column is in the file but the tool does not use it.

## Demo video

[LINK TO 3-MINUTE SCREEN RECORDING]