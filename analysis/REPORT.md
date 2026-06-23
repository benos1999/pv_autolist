# Pure Vintage — Management Accounts Analysis (2023/24)

## Executive Summary

Pure Vintage is a London vintage and Y2K ("Naughties") clothing reseller trading across roughly ten channels - permanent market stores, seasonal pop-ups, and online platforms. This report reconstructs the 2023/24 management accounts raw data (sales, costs, and inventory, reconciled against the workbook's own Overview tab) to isolate the levers that actually move profit.

The business turned £333,893 of revenue into £22,146 of net profit (6.6%). The foundational economics are strong, with cost of goods at 18.8% of revenue and platform fees a negligible 1.6%; the binding constraint is fixed overhead, which at £187k is 56% of revenue and the single largest cost. Break-even sits at roughly £318k of revenue, so the year cleared the bar by about £16k, although net profit is reported at £22k. This is likely due to uncaught income or pending transactions.

Two key findings stand out. First, revenue and return are not the same story: Kingston alone is ~49% of revenue but only breaks even on a return basis (ROI 1.09), while smaller market stalls (Portobello 1.41, Loading Bay 1.26) are the efficient earners and the online channels lose money (ROI below 1.0). Second, the constraint is cash, not the P&L: supplier buying returns 5.10 on paper but only 1.99 once unsold stock is counted, against a required 3.90 - capital is trapped in slow inventory (median 35 days to sell, mean 107).

- Revenue £333,893 - net £22,146 (6.6%), break-even ≈ £299k - 318k (as calculated in section 5).
- Margin staircase: COGS 18.8%, fees 1.6%, VAT 16.8%, fixed overhead 56% - the issue is overhead.
- Channel return does not follow revenue: Kingston ~49% of revenue at ROI 1.09; Portobello (1.41) and Loading Bay (1.26) are the efficient channels; online is loss-making.
- Buying is healthy on paper (supplier ROI 5.10) but 1.99 on a cash basis - capital tied up in slow/dead stock (median 35d, mean 107d to sell).

## 1. Background & Data

The aim of this analysis is to uncover insights which can be directly and immediately actioned, over observational, nice-to-know insights. There is wide scope for valuable analyses to be made here, but this report will focus on those which employ the richest and most detailed data.

The core of the 2023/24 Pure Vintage management accounts consists of detailed sales and inventory data with qualitative tagging and financial attributes such as per-item fees, profit, and return. Monthly P&L and weekly cashflows are also included. These have been cross-referenced and joined to perform analysis on areas of the business with meaningful impact, notably supplier return analysis and per-revenue-stream P&L.

Due to the nature of this industry, the tracking of thousands of unique items can pose challenges to detailed and robust data gathering. An audit of Pure Vintage's data collection system is detailed below. 


## 2. Headline Economics

An overview dashboard is available on the 'Overview' sheet and shown here, providing context for this report.

![Overview](figures/overview.png)

The headline here is visualised below.

Visualising the collated costs vs annual revenue shows a clear picture. Fees and VAT are unavoidable costs, and a Cost Of Goods and Services (COGS) at 18.8% of revenue is impressive compared to industry benchmarks. Therefore fixed overhead costs account for 60% of costs at the baseline. To improve net profit, cost reduction will have to occur in overheads, and a thorough audit should be commissioned.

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


This annual overview paints the dominance of the Kingston revenue stream above all others, accounting for almost 50% of revenue. Within the business context, Kingston and Brick Lane should be comparable, and yet Kingston produces twice as much revenue. Portobello, Loading Bay and Pop-up provide modest contributions.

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

4. Consider the quality of suppliers carefully. Increase spend with AMH and PVW (high sell-through and high ROI — scalable), and cap or cut the low-sell-through suppliers accumulating dead stock (Beiyuan Glasses, Hassam, Jansher, Doug, VW). Consider employing benchmarks, e.g. ROI ≥ 3.90 and STR ≥ 75%.

5. Improve mobilisation of slow stock. Supplier return is 5.10 on a P&L basis but only 1.99 in terms of cash flow - this is capital locked in unsold inventory. Introduce a markdown scheme and a scheduled cutoff beyond a certain date to convert dead stock back into working capital.

6. Invest in greater inventory & sales tracking. Item-level and sale-level tracking can return deep insights which may catalyse movement in challenging areas of the business, such as alleviating the dead stock burden. Identifying where things go wrong is the best way to prevent them.

## Methods & Considerations

- Single business, one trading year (2023/24).
- Three margin levels: merchandise margin (price − cost), gross profit in the accounts' sense (Sales price - cost of goods - fees - VAT), and net profit (after fixed overheads, taken from the Overview tab; fixed costs aren't allocated to line items).
- A few inconsistencies in tagging create anomalies: negative days-to-sale, > 100% margins or STRs. These have been excluded where possible.
- Supplier-level calculations are filtered to ≥20–30 items to avoid small-sample noise.
- Inventory shipment tracking began in April 2022, but the stock list goes back as far as December 2020. Inventory velocity analysis is not possible for items between these dates.

---

# Engineering Audit & Refactor Notes

The system that produced the data above was built and run under real time and budget constraints. This is a deliberate self-review of where the code has weaknesses, why it was shipped in that condition, and what I would change now. This is a retrospective audit with an improved technical skillset and the benefit of hindsight. Much of this program was built using AI assistance in an advisory capacity, as it was before models had significant generative coding capabilities. I will review each file individually, and cover global issues in a separate section.

Some fixes have been made for the sake of publication, such as removing hardcoded filepaths, values, and API keys, as well as clearing of debugging artefacts like print statements.


## Global Issues

1. **Modularity** - Code is often repeated to account for differences in listing processes between Shopify stores and listing type. This is an issue across the program and should be broken down into functions
2. **Error Handling** - There is almost no error handling, bar some naked `except:` blocks. Given this is intended for non-technical users, error handling would be essential to prevent crashing and debugging. 
3. **Inter-panel Context** - The program currently saves extracted text features between panels by reading and writing to title_tags.json, which is inefficient at best. This should be refactored to write to a dataclass.
4. **Testing** - Testing would assist with the modularity of the program, as it incorporates several dependencies.
5. **Improvements** - Features such as fuzzy matching, improved photo manipulation, and a review page could all improve the software's robustness. It also risks becoming over-specific, should there be changes to listing styles or systems within the business.
6. **Hygiene** - Variable naming is non-descriptive and ambiguous.
7. **Shipability** - There are still several local dependencies for shared assets, such as the stock list filepath. This makes installation on multiple devices challenging.

## Per-file Review

### `books/orders_update.py`

It is constituted of two halves of almost identical code, covering 2 separate Shopify API endpoints for 2 different stores - Pure Vintage and Naughties. Errors also remain uncaught. This should be reduced to one function, with the store and listing style passed in as parameters.

### `books/stock_list_update.py`

This uses 3 `for` loops, with one being nested - this is error-prone and expensive. There is a lot of awkward datatype manipulation which is unnecessary and is an artifact of rushed debugging.

### `pv_autolist/images.py`

Well broken down into functions, but with ambiguous file naming, which requires images to be input in a very specific order. Allowing for selection of images in the gui would create a more intuitive program.

### `pv_autolist/inventory.py`

Simple one-function file. It does not check if the csv exists prior to accessing it, and has no error handling block which could lead to a crash.

### `pv_autolist/labels.py`

`print_label` has a hard-coded `300`, a printer-specific value, which should be derived from `bmp.size` or passed in as a parameter. Limits would also need to be imposed on 'notes' text length to avoid overlap with other features.


### `pv_autolist/shopify_client.py`

Handles shopify API calls in a robust way, but again lacks error handling in a naturally fragile part of the process.

### `pv_autolist/tagging.py`

`tagging.on_extract` takes the wx text controls as arguments, writes back into the widgets, and writes `title_tags.json` as a side effect. It works, but it tangles the tag logic up with the UI, so neither can be tested on its own. The cleaner shape is `extract_tags(title) -> ListingTags` returning a plain object, with all the widget reading and writing kept in the panel where it belongs.

### `pv_autolist/gui/`

The gui is fairly formulaic code, so does not have many areas in need of improvement. There are some areas where non-gui code is executed within these scripts, which should be separated to external functions. `details_panel.on_post` also does far too much in one place - it creates the Shopify product, generates the label, appends the CSV row, prints, and switches the page, all from a single event.
