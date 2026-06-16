# Pure Vintage — Management Accounts Analysis (2023/24)

## Executive Summary
_3–5 sentences for a hiring manager who won't open the notebook. State the business, the data,
and the 2–3 punchline findings + recommendations. Suggested figures to quote (from the notebook):_




- Revenue **£333,893** across two ranges and ~10 channels.
- Margin staircase: **81% merchandise → 63% gross (after fees+VAT) → 6.6% net** (after overheads).
- **Fixed overhead, not fees, is the dominant drag** — reframes the priority toward throughput.
- **£99k** of listed value tied up in unsold/dead stock; clear sell-through plateau.

## 1. Background & Data

The aim of this analysis is to uncover insights which can be directly and immediately actioned, over observational, nice-to-know insights. There is wide scope for valuable analyses to be made here, but will focus on those which employ the richest and most detailed data.

The core of the 2023/24 Pure Vintage management accounts consist of detailed sales and inventory data with qualitative tagging and financial attributes such as per-item fees, profit, and return. Monthly P&L and weekly cashflows are also included. These have been cross-referenced and joined to perform analysis on areas of the business with meaningful impact, notably supplier return analysis and per-revenue-stream P&L.

Due to the nature of this industry, the tracking of thousands of unique items can pose challenges to detailed and robust data gathering. An audit of Pure Vintage's data collection system is detailed below. 

An overview dashboard is available on the 'Overview' sheet and shown here, providing context for this report.

![Overview](figures/overview.png)

The headline here is visualised in 2a.

### 2a. Headline Economics
_Walk through the KPI table. Emphasise the three distinct margin levels and that the line-item
reconstruction ties out to the workbook's own Overview tab (validation = credibility)._

Visualising the collated costs vs annual revenue shows a clear picture. Fees and VAT are unavoidable costs, and a Cost Of Goods and Services (COGS) at 18.8% of revenue is impressive compared to industry benchmarks. Therefore fixed overhead costs account for 60% of costs at the baseline. To improve net profit, costs reduction will have to occur in overheads, and a thorough audit should be comissioned.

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


This annual overview paints the dominance of the Kingston revenue stream above all others, acccounting for almost 50% of revenue. Within the business context, Kingston and Brick Lane should be comparable, and yet Kingston produces twice as much revenue. Portobello, Loading Bay, Pop-Up and Upmarket provide modest contributions.

![Channels](figures/04_channels.png)

### 3b. ROI by Stream

Return on Investment (ROI) represents the total profits divided by costs, including shared costs here, divided proportionally by profit share. If ROI = 1, the profits equal the costs.

This shifts our perspective of channel contribution significantly. While Kingston and Brick Lane provide the majority of revenue, the ROI shows that they only just break even with ROI of 1.09 and 1.00 respectively. Portobello and Loading Bay outperform other channels when considering both ROI and revenue. This can be quantified in 2d.

![ROI By Stream](figures/ROI_stream.png)

### 3c. Net Profit by Steam Over Time

Net profit is the most valuable metric we can track, combining return and revenue to show what makes a difference in real terms. Net profit over the year is shown below for the 4 major and in-person revenue streams. Seasonality is also an important factor in fasion retail, but dedicated analysis requires several years of data. Nonetheless, seasonal trends are visible with dips in profit in January, after the holiday season, and in April & May, the change of season before warmer temperatures in summer.

This stacked area chart shows how profitability and revenue interact per channel. Despite Brick Lane having a significantly higher revenue than Portobello, the net profit is frequently equal or greater for Portobello. 

Returning to our original question, a review of whether scaling of high-ROI channels such as Loading Bay and Portobello is viable, and increasing ROI through cost cutting is possible in channels such as Kingston, should be carried out.

![Net Profit By Stream](figures/Net_share.png)

# Supplier & Inventory

### 4a. Velocity & pricing
![Velocity vs price](figures/07_velocity_pricing.png)

_Days-to-sale distribution; whether the top price bands sell materially slower (overpricing
signal). Recommendation on markdown timing / price calibration._

### 4b. Supplier ROI

![Supplier ROI](figures/08_supplier_quadrant.png)

## 5. Minimum spend
 
![Minimum Spend Flowchart](figures/minimum_spend.png)

## 6. Recommendations
_Bullet the 3–4 recommendations from the notebook's findings cell, each one line, each tied to the
section that evidences it._

Reccomendations:
Increase AMH/PVW supply, as well as naughties revenue
Kingston lacks in months where Loading Bay does well, are resources be reallocated
Brick Lane is a loss maker, remove if possible

Improve Inventory tracking, as could offer powerful tool, especially with high required spend on stock

## Methods & caveats
_Lift from the notebook's closing cell: single business / one year; the three margin definitions;
data-cleaning (negative days-to-sale dropped, Type casing normalised, small-sample filters);
STR can exceed 100% where stock sold spans periods._

---

<!-- SKELETON — an honest engineering self-review. The point of this part is to show judgement:
     for each item use the pattern  CURRENT → WHY IT SHIPPED → HOW I'D REFACTOR.
     Source material: CLAUDE.md "Known structural debt" + the books/ scripts. -->

# Engineering audit & refactor notes

> _Intro: this is a deliberate self-review of the system that produced the data above. It's here to
> show I can critique my own code and prioritise improvements — not a list of excuses. Framing: what
> exists, why it was acceptable under real-world time pressure, and what I'd change now._

## Summary table
<!-- A quick scan: issue | severity | effort. 5–8 rows. -->
| Area | Issue | Severity | Effort |
|------|-------|----------|--------|
| _orders_update.py_ | _duplicated try/except blocks, bare `except:`_ | _High_ | _Med_ |
| _details panels_ | _`on_post` does too much (create+label+CSV+print+nav)_ | _Med_ | _Med_ |
| _tagging.on_extract_ | _not pure; mutates wx widgets + writes JSON_ | _Med_ | _Low_ |
| _state_ | _`title_tags.json` as IPC instead of a typed object_ | _Med_ | _Med_ |
| _deps_ | _Pipfile incomplete vs actual imports_ | _Low_ | _Low_ |

## A1. `books/orders_update.py` — the worst offender
<!-- CURRENT: ~280 lines, the PV and Naughties branches are near-identical, nested try/except
     with bare `except:` swallowing everything, `datetime` imported twice (module + names).
     WHY: written under deadline to get the month-end numbers out.
     REFACTOR: one parameterised `write_orders(session, locations, channels, writer)`; a single
     `apportion_price()` helper replacing the duplicated price-split; named exceptions; pull the
     channel/Y2K routing into a small classifier. Add a top-of-file docstring. -->

## A2. Fat panel handlers — `details_panel.on_post` (and the online twin)
<!-- CURRENT: one handler does product creation + label gen + CSV append + print + page switch.
     REFACTOR: extract a `post_listing()` service called by MainFrame between `details_done`
     and the page switch; handler keeps only widget I/O. -->

## A3. `tagging.on_extract` should be pure
<!-- CURRENT: takes wx text controls, writes back to widgets, and writes title_tags.json as a
     side effect. REFACTOR: `extract_tags(title) -> ListingTags`; widget I/O moves to the panel. -->

## A4. Replace `title_tags.json` IPC with a `ListingState` dataclass
<!-- CURRENT: panels communicate by reading/writing a JSON file on disk. REFACTOR: a typed
     in-memory dataclass passed through the flow; serialise only at the Shopify boundary. -->

## A5. Smaller items
<!-- labels.print_label magic 300 → derive from bmp.size / make a param.
     requirements.txt to replace the incomplete Pipfile.
     Test coverage: none today — note the 2–3 highest-value units to test first
     (tag extraction, price apportionment, stock_list row coercion). -->

## What I'd do first
<!-- 1–2 sentences prioritising: highest value-to-effort = (1) orders_update refactor + a couple
     of unit tests on the price-apportionment logic, since that feeds the published analysis. -->
