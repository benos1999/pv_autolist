# Pure Vintage — Management Accounts Analysis (2023/24)

## Executive Summary

Pure Vintage is a London vintage and Y2K ("Naughties") clothing reseller trading across roughly ten channels - permanent market stores, seasonal pop-ups, and online platforms. This report reconstructs the 2023/24 management accounts raw data (sales, costs, and inventory, reconciled against the workbook's own Overview tab) to isolate the levers that actually move profit.

The business turned £333,893 of revenue into £22,146 of net profit (6.6%). The foundational economics are strong, with a cost of goods is 18.8% of revenue and platform fees a negligible 1.6%; the binding constraint is fixed overhead, which at £187k is 56% of revenue and the single largest cost. Break-even sits at roughly £318k of revenue, so the year cleared the bar by about £16k. although net profit is reported at £22k. This is likely due to unchaught income or pending transactions.

Two key findings stand out. First, revenue and return are not the same story: Kingston alone is ~49% of revenue but only breaks even on a return basis (ROI 1.09), while smaller market stalls (Portobello 1.41, Loading Bay 1.26) are the efficient earners and the online channels lose money (ROI below 1.0). Second, the constraint is cash, not the P&L: supplier buying returns 5.10 on paper but only 1.99 once unsold stock is counted, against a required 3.90 - capital is trapped in slow inventory (median 35 days to sell, mean 107).

- Revenue £333,893 - net £22,146 (6.6%), break-even ≈ £299k - 318k (as calulated in section 5).
- Margin staircase: COGS 18.8%, fees 1.6%, VAT 16.8%, fixed overhead 56% - the issue is overhead.
- Channel return does not revenue: Kingston ~49% of revenue at ROI 1.09; Portobello (1.41) and Loading Bay (1.26) are the efficient channels; online is loss-making.
- Buying is healthy on paper (supplier ROI 5.10) but 1.99 on a cash basis - capital tied up in slow/dead stock (median 35d, mean 107d to sell).

## 1. Background & Data

The aim of this analysis is to uncover insights which can be directly and immediately actioned, over observational, nice-to-know insights. There is wide scope for valuable analyses to be made here, but will focus on those which employ the richest and most detailed data.

The core of the 2023/24 Pure Vintage management accounts consist of detailed sales and inventory data with qualitative tagging and financial attributes such as per-item fees, profit, and return. Monthly P&L and weekly cashflows are also included. These have been cross-referenced and joined to perform analysis on areas of the business with meaningful impact, notably supplier return analysis and per-revenue-stream P&L.

Due to the nature of this industry, the tracking of thousands of unique items can pose challenges to detailed and robust data gathering. An audit of Pure Vintage's data collection system is detailed below. 


## 2. Headline Economics

An overview dashboard is available on the 'Overview' sheet and shown here, providing context for this report.

![Overview](figures/overview.png)

The headline here is visualised below.

Visualising the collated costs vs annual revenue shows a clear picture. Fees and VAT are unavoidable costs, and a Cost Of Goods and Services (COGS) at 18.8% of revenue is impressive compared to industry benchmarks. Therefore fixed overhead costs account for 60% of costs at the baseline. To improve net profit, costs reduction will have to occur in overheads, and a thorough audit should be commissioned.

![Margin staircase](figures/03_margin_waterfall.png)

## 3. By-Channel Analysis
Pure Vintage has a diverse set of revenue streams, with in-person and online channels, each with unique demographics, costs, and challenges. The essential question here is - Which channels can return pure profit, and which can provide scale?

Context is essential to understand the relativity of each stream and ensure our analyses are proportional, so a summary is provided here:

- Kingston - Permanent Brick-and-Mortar store in a shopping centre in SW London, open 7 days per week
- Brick Lane - Permanent store in the Brick Lane Vintage Market, a highly-esteemed bazaar in east London, popular with tourists, open 7 days per week
- Portobello - Famous second-hand fashion market in west London, open 3 days per week
- Loading Bay - Pop-up stall also in Brick Lane, but only open from December onwards
- Pop-up - Various one-off events
- Vinted, Depop, Ebay, Website, Etsy - Online platforms with items posted intermittently

### 3a. Channel Revenue Share


This annual overview paints the dominance of the Kingston revenue stream above all others, accounting for almost 50% of revenue. Within the business context, Kingston and Brick Lane should be comparable, and yet Kingston produces twice as much revenue. Portobello, Loading Bay, Pop-Up and Upmarket provide modest contributions.

![Channels](figures/04_channels.png)

### 3b. ROI by Stream

Return on Investment (ROI) represents the total profits divided by costs, including shared costs here, divided proportionally by profit share. If ROI = 1, the profits equal the costs.

This shifts our perspective of channel contribution significantly. While Kingston and Brick Lane provide the majority of revenue, the ROI shows that they only just break even with ROI of 1.09 and 1.00 respectively. Portobello and Loading Bay outperform other channels when considering both ROI and revenue, as quantified in §3c. The online channels, by contrast, are loss-making: the website returns just 0.79 and the other platforms 0.86, both below the break-even line of 1.0 — they cost more to run than they bring in, before even accounting for listing labour.

![ROI By Stream](figures/ROI_stream.png)

### 3c. Net Profit by Stream Over Time

Net profit is the most valuable metric we can track, combining return and revenue to show what makes a difference in real terms. Net profit over the year is shown below for the 4 major and in-person revenue streams. Seasonality is also an important factor in fashion retail, but dedicated analysis requires several years of data. Nonetheless, seasonal trends are visible with dips in profit in January, after the holiday season, and in April & May, the change of season before warmer temperatures in summer.

This stacked area chart shows how profitability and revenue interact per channel. Despite Brick Lane having a significantly higher revenue than Portobello, the net profit is frequently equal or greater for Portobello. 

Returning to our original question, a review of whether scaling of high-ROI channels such as Loading Bay and Portobello is viable, and increasing ROI through cost cutting is possible in channels such as Kingston, should be carried out.

![Net Profit By Stream](figures/Net_share.png)

## 4. Supplier & Inventory

The backbone of a vintage clothing company is its supply. Reliably sourcing quality products to fit trends, seasons, and the company's customer base requires a careful eye, and can be simplified with the following analyses. Using stock lists, sales data, and 'Incoming Stock' shipment manifests, important insights of supplier performance can be gained.

### 4a. Velocity & pricing

'Dead' stock can hinder returns, locks value into non-liquid assets, and can throttle cashflow. This chart shows the distribution of days-to-sale, with a median of 35 days, i.e. 50% of items take longer than 35 days to sell. A long tail shows a large proportion of items going 100+ days without sale. At this point, items are falling out of season and trend cycles, exacerbating this issue. Sell-through analysis can help, but strategies to mobilise this stock is also essential, such as price markdown at 35 days, stock rotation, or adjusting pricing strategy.

![Velocity vs price](figures/07_velocity_pricing.png)


### 4b. Supplier ROI

The simplest action that can make a real difference to the business P&L is to buy more or less from different suppliers. This chart reduces the dimensionality of the quality of suppliers to something readable. Simply, suppliers in the top right are better, with higher ROIs and sell-through rates (STR). The size and colour of each bubble just provides context, with colour as total profit, and the size showing number of units sold. 

This poses a similar question as with sales channels; which suppliers are profitable, and which are able to scale? This is illustrated by Humberto and Ihor, which both have high total profit, but return is limited - these are clearly expensive to buy as well as to sell, but as the STR is high, it makes them scalable.

Each supplier has to be taken within context, but this chart helps to visualise their respective strengths. However, clear takeaways include buying less from Hassam, Jansher, Beiyuan Glasses, Doug, and VW.

![Supplier ROI](figures/08_supplier_quadrant.png)

## 5. Minimum spend
 
Collating the data from the P&L and supplier ROI analysis, we can reverse engineer minimum revenue and supplier ROI - an extremely valuable benchmark which can be used directly with the overview dashboard to contextualise recent company performance. An important distinction made in the supplier analysis is Supplier Return vs Real return. Real return accounts for all stock purchased including dead stock. This is important for cashflow purposes, but creates skew in analysis, as if a big shipment had just been delivered, the ROI would plummet. Required Supplier ROI refers to non-real return.

![Minimum Spend Flowchart](figures/minimum_spend.png)

## 6. Recommendations

Each recommendation is tied to the section that evidences it and, where possible, quantified.

1. Treat fixed overhead as the primary lever. Overhead is £187k — 56% of revenue and the largest single cost, dwarfing the £5.3k of platform fees. With net profit at just £22k, even a 5% overhead reduction could lift net profit by roughly 40%. Commission an overhead audit before pursuing marginal pricing gains.

2. Reallocate effort toward high-ROI channels. Portobello (1.41) and Loading Bay (1.26) earn more per pound spent than the revenue-dominant Kingston (1.09). They are also seasonally complementary: Loading Bay peaks December–March, exactly when Kingston dips into the red (January). This is of course subject to real-world context - Some channels are not easily scalable.

3. Seriously consider the viability of Brick Lane and online. Brick Lane is the #2 revenue stream yet only breaks even (ROI 1.00), and the two online streams actively lose money (Website 0.79, Online Platforms 0.86) on negligible volume. Investigate Brick Lane's cost base (rent and staffing relative to Kingston), and either fix online P&L or wind it down. 

4. Consider the quality of suppliers carefully. Increase spend with AMH and PVW (high sell-through and high ROI — scalable), and cap or cut the low-sell-through suppliers accumulating dead stock (Beiyuan Glasses, Hassam, Jansher, Doug, VW). Consider emploting benchmarks, e.g. ROI ≥ 3.90 and STR ≥ 75%.

5. Improve mobilisation of slow stock. Supplier return is 5.10 on a P&L basis but only 1.99 in terms of cash flow - this is capital locked in unsold inventory. Introduce a markdown scheme and a scheduled cutoff beyond a certain date to convert dead stock back into working capital.

6. Invest in greater inventory & sales tracking. Item-level and sale-level tracking can return deep insights which may catalyse movement in challenging areas of the business, such as alleviating the dead stock burden. Identifying where things go wrong is the best way to prevent them.

## Methods & caveats

- Single business, one trading year (2023/24) — directional, not generalisable.
- Three margin levels are kept distinct: merchandise margin (`price − cost`), gross
  profit in the accounts' sense (the per-line `Profit` column, after fees & VAT, which sums to
  the Overview "Gross Profit"), and net profit (after fixed overheads, taken from the
  Overview tab — fixed costs aren't allocated to line items).
- A few negative `days-to-sale` values (data entry) were dropped; `Type` casing was normalised.
- Supplier and QC views are filtered to ≥20–30 items to avoid small-sample noise.

---

# Engineering audit & refactor notes

The system that produced the data above was built and run under real time pressure, and it shows in places. This is a deliberate self-review of where the code is weak, why it shipped that way, and what I would change now. The point is not to list excuses - it is to be honest about the trade-offs and to prioritise the fixes that actually matter.

## Summary table

| Area | Issue | Severity | Effort |
|------|-------|----------|--------|
| `orders_update.py` | Duplicated try/except blocks, bare `except:` | High | Med |
| Details panels | `on_post` does too much (create + label + CSV + print + nav) | Med | Med |
| `tagging.on_extract` | Not pure; mutates wx widgets and writes JSON | Med | Low |
| State | `title_tags.json` as IPC instead of a typed object | Med | Med |
| Dependencies | Pipfile incomplete vs actual imports | Low | Low |

## A1. `books/orders_update.py`

It runs to around 280 lines, and the two halves - the Pure Vintage and Naughties branches - are near-identical copies of each other. Errors are caught with nested, bare `except:` blocks that swallow everything, which makes a failed month-end run hard to diagnose, and `datetime` is imported twice. It shipped this way because it was written under deadline to get the month-end numbers out, and once it worked I never went back to it.

The fix is to collapse the two branches into one parameterised `write_orders(session, locations, channels, writer)`, pull the duplicated price-split into a single `apportion_price()` helper, replace the bare excepts with named exceptions, and move the channel/Y2K routing into a small classifier. A top-of-file docstring would help too.

## A2. `details_panel.on_post`

`details_panel.on_post`, and its online twin, does far too much in one place - it creates the Shopify product, generates the label, appends the CSV row, prints, and switches the page, all from a single handler. That makes it hard to test and hard to change one step without disturbing the rest. I would pull the real work into a `post_listing()` service called from MainFrame between `details_done` and the page switch, leaving the handler to deal only with the widgets.

## A3. `tagging.on_extract` should be pure

`tagging.on_extract` takes the wx text controls as arguments, writes back into the widgets, and writes `title_tags.json` as a side effect. It works, but it tangles the tag logic up with the UI, so neither can be tested on its own. The cleaner shape is `extract_tags(title) -> ListingTags` returning a plain object, with all the widget reading and writing kept in the panel where it belongs.

## A4. Replace `title_tags.json` IPC with a `ListingState` dataclass

Panels currently talk to each other by reading and writing `title_tags.json` on disk. It was the quickest way to pass state between pages, but a JSON file is a fragile channel for something that only needs to live in memory for the length of one listing. I would replace it with a typed `ListingState` dataclass passed through the flow, and only serialise at the Shopify boundary where it is actually needed.

## A5. Smaller items

A few loose ends. `labels.print_label` has a magic `300` baked into it that is really printer-specific - it should be derived from `bmp.size` or passed in as a parameter. The `Pipfile` was incomplete against what the code actually imports, which is why there is now a `requirements.txt`. And there are no tests at all today; if I added a handful, the highest-value units to cover first are tag extraction, price apportionment, and the stock-list row coercion - the last two because they feed straight into the numbers in this report.

## What I'd do first

If I only had an afternoon, I would refactor `orders_update.py` and put a couple of unit tests around the price-apportionment logic. That is the code feeding the published analysis, so getting it wrong quietly corrupts every figure above it - which makes it the clearest case of value for effort.
