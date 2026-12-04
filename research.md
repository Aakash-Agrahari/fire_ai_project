# Research: Maruti Food Park paddy and rice stock and margin

Date: [04th December 2026]
Place: Maruti Food Park, Pokharapali, Parasi, Lumbini Province, Nepal
Person: Binod Agrahari, owner of the shop ([relation to me - Brother])

## The problem in 5 lines

1. Binod runs a shop that buys paddy/rice from farmers and sells it to people who buy rice in wholesale and also to rice mill factories.
2. He buys at one price and sells at another, and the prices change through the season.
3. Right now he tracks this in notebook, so he cannot quickly see which variety earns the most per kg.
4. He also decides how much stock to hold by feel, and sometimes runs short or sits on stock.
5. I will build a small tool that reads his own purchase and sale records and shows margin per variety and how many days of stock are left.

## Two existing solutions and why they do not fit

**1. Billing and ledger apps (e.g. Vyapar, Khatabook)**
These record sales, customers and payments. But payments are not possible here due to geographical reasons. They are built around invoices and customer credit, not around a buy-low/sell-high grain trader who needs margin per variety and stock-days-left. He would also have to enter every transaction in an app, and he is not that used to technology.

**2. His current paper notebook or memory**
It works for him today, but it only records what happened. It does not compare buy and sell prices, and it does not warn him when margin is thin or stock is low.

## Sources I read

**Source 1**: "Govt increases minimum support price of paddy by up to Rs 232 per quintal", myRepublica, 26 May 2026 Link: https://myrepublica.nagariknetwork.com/news/govt-increases-minimum-support-price-of-paddy-by-up-to-rs-232-per-quintal-35-93.html

For 2026/27 the government fixed the floor price at Rs 3,660 per quintal for short grain (coarse) paddy and Rs 3,860 for medium paddy, up Rs 197 and Rs 232 from last year.
The floor price is calculated from cost of production, transport and inflation, and exists to protect farmers from being underpaid by middlemen and traders.
For my tool: this is a reference point to compare the actual buying price against, not a price he is forced to pay.

**Source 2**: "Food Management and Trade Company Limited Fails to Start Paddy Procurement in Banke", Ratopati / RSS, 27 Nov 2026 Link: https://english.ratopati.com/story/88495/paddy-procurement-process-has-not-yet-begun-in-banke

This season the government buying agency has not started buying in Banke, so farmers are selling to traders at Rs 500 to Rs 1,000 per quintal below the support price.
Farmers say they sell cheaply because they lack storage space and need cash for festival and household expenses, so timing strongly affects the price a buyer like him can get.
For my tool: real buying prices move week to week and differ from the official price, so the tool must use his own recorded prices.

Extra context (Nov 2026): a Khabarhub digest reported local Bardiya market prices of around Rs 2,900 per quintal for coarse paddy and Rs 4,000 for fine varieties, with some farmers selling as low as Rs 2,800. Link: https://english.khabarhub.com/2026/17/575849/

## What I will build

A script that reads `data.csv` (my own records that I collected) and prints average margin per variety and days of stock left, with a warning when margin is negative or stock is low.
