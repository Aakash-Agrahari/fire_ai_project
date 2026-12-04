# Research: [Shop name]'s paddy and rice stock and margin

Date: [DD Month 2026]
Place: [Shop name], [area/tole], near [landmark]
Person: [Full name], owner of the shop ([relation to me, e.g. my uncle])

## The problem in 5 lines

1. [Name] runs a shop that buys paddy/rice from farmers and sells it on, at [Place].
2. He buys at one price and sells at another, and the prices change through the season. [CONFIRM WITH HIM: what he says is hardest to guess.]
3. Right now he tracks this in [notebook / memory / nothing], so he cannot quickly see which variety earns the most per kg.
4. [He also decides how much stock to hold by feel, and sometimes runs short or sits on stock. CONFIRM WITH HIM.]
5. I will build a small tool that reads his own purchase and sale records and shows margin per variety and how many days of stock are left.

## Two existing solutions and why they do not fit

**1. Billing and ledger apps (e.g. Vyapar, Khatabook)**
These record sales, customers and payments. [VERIFY by checking the app yourself.] They are built around invoices and customer credit, not around a buy-low/sell-high grain trader who needs margin per variety and stock-days-left. [Name] would also have to enter every transaction in an app, and [add your own reason, e.g. he is not used to a smartphone app / language].

**2. His current paper notebook or memory**
It works for him today, but it only records what happened. It does not compare buy and sell prices, and it does not warn him when margin is thin or stock is low. [Describe what you actually saw him use.]

## Sources I read

**Source 1:** "Paddy floor price for 2025-26 harvest goes up over 1 percent", Kathmandu Post, 15 Aug 2025
Link: https://kathmandupost.com/money/2025/08/15/paddy-floor-price-for-2025-26-harvest-goes-up-over-1-percent
- [Your note 1: what the government fixed, e.g. Rs36.28/kg common paddy, Rs34.63/kg mota dhan.]
- [Your note 2: what this means for what a shop like [Name]'s pays.]
- [Your note 3: how it affects my tool, e.g. buy price has a government reference point.]

**Source 2:** "Farmers in Nepal's Kailali struggle to sell paddy", Kathmandu Post via Asia News Network, 15 Dec 2025
Link: https://asianews.network/farmers-in-nepals-kailali-struggle-to-sell-paddy/
- [Your note 1: traders were paying well below the government price.]
- [Your note 2: so real buying prices differ from official ones, which is why I use his actual prices.]
- [Your note 3: what I noticed that matched or differed from his shop.]

## What I will build

A script that reads `data.csv` (my own records from [Name]'s shop) and prints average margin per variety and days of stock left, with a warning when margin is negative or stock is low.
