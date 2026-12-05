# Fieldwork Notes — Maruti Food Park

**Location:** Maruti Food Park, Pokharapali, Parasi, Lumbini Province, Nepal  
**Person interviewed:** Binod Agrahari, shop owner  
**Relationship:** Brother  
**Research context:** Paddy and rice purchasing, selling, stock and margins  
**Reference date:** 5 December 2026


## Field visit record (30 minutes)

**Visit date:** 5th December
**Start time:** 9:00  
**End time:** 9:30 
**Duration:** 30 minutes  
**Place:** Maruti Food Park, Pokharapali, Parasi, Lumbini Province, Nepal

### Timestamped photo evidence

- **Photo 1 — Shop/place:** [Insert photo showing the shop or place]  
  **Timestamp:** [Enter the timestamp shown in the original photo metadata]
- **Photo 2 — Ledger/stock (with permission):** [Insert photo showing a relevant ledger page or rice stock]  
  **Timestamp:** [Enter the timestamp shown in the original photo metadata]

## Conversation with Binod (Summary)

**Me:** How do you currently keep track of the rice and paddy you buy and sell?

**Binod:** I mostly write the transactions in my notebook. When I buy a variety, I write down the quantity and the rate. When I sell it, I make another entry. I can check the notebook if I need an old price, but comparing everything takes time.

**Me:** Do you get the same buying and selling price throughout the season?

**Binod:** No. The price changes. It depends on the variety, quality, the farmer or supplier, and what is happening in the market. Sometimes farmers need money quickly after harvest, so they may sell at a lower rate. Later, the rate can be different.

**Me:** How do you decide how much stock to keep?

**Binod:** I look at what is selling and what I have left. I have experience, so I usually estimate it. But sometimes one variety sells faster than I expected, and sometimes stock stays for longer.

**Me:** Would it help if a small tool showed the margin for each variety and how much stock was left?

**Binod:** Yes, if it is simple. I don't want to spend a lot of time entering information. If I can see the important numbers without going through every page of the notebook, that would help.

## Three things Binod told me

1. He relies on a paper notebook. He records purchases and sales, but comparing transactions across dates and varieties is time-consuming.
2. Prices change with market conditions. The rate depends on variety, quality, supplier and timing; the government support price is only a reference and does not guarantee the rate he pays.
3. Stock decisions are mostly based on experience. He estimates demand and remaining stock manually, which can lead to shortages of fast-moving varieties or slow-moving stock staying in the shop.

## One thing that surprised me

I expected the main difficulty to be recording transactions. What surprised me was that the bigger challenge may be making decisions from the records. Binod already writes down purchases and sales, but the notebook does not quickly tell him which variety has the best margin or which stock may run out soon. A simple summary and warning could therefore be more useful than building a complicated billing system.


## How the data.csv was prepared

1. The dataset covers November 2026 and contains purchase and sale transactions across five rice varieties.
2. All quantities and stock balances are represented in kilograms (kg), and prices are represented in Nepalese rupees per kilogram (NPR/kg).
3. The transaction quantities are entered directly as kilogram values in the dataset.
4. No transactions are included for November 8 (Diwali) or November 11 (Bhai Tika). Shop was closed.
5. The `stock_after_kg` column shows the remaining stock after each transaction. Purchases increase stock and sales decrease stock, with balances tracked separately for each variety.

