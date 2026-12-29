<p align="center">
  <a href="https://www.ainvest.com/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/ainvest-white.svg">
      <img src="assets/ainvest.svg" alt="AInvest" width="304">
    </picture>
  </a>
</p>

# AInvest Financial Data MCP

[AInvest](https://www.ainvest.com/) gives AI assistants read-only access to **1,800+ financial indicators** across US stocks, ETFs, macroeconomics, government bonds and crypto. Compare earnings with analyst estimates, look up insider trades or check how much of an ETF is invested in a single company.

[Installation](#installation) · [Featured Financial Metrics](#featured-financial-metrics) · [Research examples](#research-examples) · [Tool reference](https://docs.ainvest.com/docs/financial-data-mcp/tools)

## Installation

**For agents** — Follow the [installation guide](INSTALL.md) to set up the MCP connection and the [AInvest Financial Data skill](skills/ainvest-financial-data/SKILL.md) together. The skill covers metric selection, period alignment, research workflows and source links.

> Install AInvest Financial Data from this repository for my current client. Follow INSTALL.md, preserve my existing settings, and verify the connection with the Apple gross margin query.

For MCP access alone, use one of the options below. Skip this step if your plugin already provides the connection.

Access is free with an AInvest account. Usage limits apply. You need an MCP client that supports remote connections over Streamable HTTP and OAuth.

**Server URL**

```text
https://open.ainvest.com/mcp
```

1. In your client’s settings, add a remote MCP server named `ainvest-finance-data`.
2. Paste the URL above. If your client asks for a transport, select **Streamable HTTP**.
3. Connect and sign in to AInvest when prompted. Review the requested permissions and select **Allow**.

**Try your first query**

> Use AInvest to find Apple’s latest reported quarterly gross margin. Show the fiscal quarter, the margin as a percentage and the metric ID.

### Or ask your coding agent

If your agent can edit MCP settings, paste this into the chat.

> Add AInvest as a remote MCP server at `https://open.ainvest.com/mcp` using Streamable HTTP, prompt me to sign in if needed, then use AInvest to find Apple’s latest reported quarterly gross margin and fiscal quarter.

### Claude Code

For the skill and MCP together, run this inside Claude Code 2.1.275+ once the plugin is available on the repository's default branch:

```text
/plugin install ainvest-financial-data --marketplace Ainvest-Financial/ainvest-financial-data-mcp
```

For a local checkout, follow [INSTALL.md](INSTALL.md). For MCP alone:

```sh
claude mcp add --transport http ainvest-finance-data --scope user https://open.ainvest.com/mcp
```

This adds AInvest across your projects. If prompted, open `/mcp` in Claude Code and select `ainvest-finance-data` to sign in.

### Codex CLI

```sh
codex mcp add ainvest-finance-data --url https://open.ainvest.com/mcp
```

If you still need to sign in, run `codex mcp login ainvest-finance-data`.

### Cursor and VS Code

[![Add to Cursor](assets/add-to-cursor.svg)](https://cursor.com/en/install-mcp?name=ainvest-finance-data&config=eyJ1cmwiOiJodHRwczovL29wZW4uYWludmVzdC5jb20vbWNwIn0%3D) [![Add to VS Code](assets/add-to-vscode.svg)](https://vscode.dev/redirect/mcp/install?name=ainvest-finance-data&config=%7B%22type%22%3A%22http%22%2C%22url%22%3A%22https%3A%2F%2Fopen.ainvest.com%2Fmcp%22%7D)

Confirm the server details in your editor, then sign in to AInvest when prompted.

**Manual setup in Cursor** — [View mcp.json](examples/cursor/mcp.json). For a new setup, copy the file to `~/.cursor/mcp.json`. If you already have servers configured, merge only the `ainvest-finance-data` entry into your existing `mcpServers` object. Use either the install button or the manual setup.

[AInvest setup guide](https://docs.ainvest.com/docs/financial-data-mcp) · [Run an offline earnings example](#apple-earnings-bridge)

## Featured Financial Metrics

Explore a selection of metrics from AInvest’s catalog of 1,800+ financial indicators.

| Category | Example metrics and data |
| --- | --- |
| **AInvest Stock Scores** | Overall, fundamental, technical and sentiment scores, with separate scores for valuation, financial health, past performance, growth and dividends |
| **Earnings & Estimates** | Consensus EPS and revenue estimates, reported results, expected and actual release dates, links to original announcements |
| **Valuation** | Forward P/E, fiscal-year highs and lows for P/E and EV/EBITDA, market cap to net current asset value |
| **Financial Statements** | Revenue, deferred revenue, stock-based compensation, operating cash flow, capital expenditures, free cash flow |
| **Growth & Profitability** | Five-year EPS growth (CAGR), return on invested capital, return on equity, operating margin |
| **Working Capital & Debt** | Days sales outstanding, inventory days, net debt to equity, interest coverage |
| **Banking & Insurance** | Net interest income, loan loss provisions, allowance for credit losses, total deposits, insurance service revenue |
| **Company Profiles** | Industry, CEO, employee count, total shares issued, free float |
| **Insider Trading** | SEC Form 4 purchases and sales by executives and directors, transaction dates, share counts, prices and summaries by insider |
| **Initial Public Offerings (IPOs)** | Listing dates, final offer prices, shares offered, proceeds, overallotment shares sold and underwriting fees |
| **Dividends** | Latest ex-dividend date, cash dividend per share, dividend yield, payout ratio and consecutive years of dividend growth |
| **Share Buybacks** | Cash spent on common stock repurchases and buyback yield |
| **Corporate Actions** | Upcoming and historical dividend and stock split dates |
| **Market Calendars** | Earnings announcements, IPO schedules and economic releases |
| **Company & Market News** | Recent headlines, company news and financial news flashes, with article links when available |
| **ETF Holdings & Allocation** | Top holdings and weights, exposure by sector and region, holdings disclosure dates and related funds |
| **ETF Structure & Flows** | Benchmark, replication strategy, expense ratio, net creations and redemptions, premium or discount to NAV |
| **ETF Scores & Risk** | 30-day score change, explanations for changes in flow and momentum scores, maximum drawdown, Sortino ratio |
| **Inflation & Labor** | Core PCE, five-year inflation expectations, nonfarm payrolls, initial and continuing jobless claims |
| **Economic Activity & Energy** | Single-family housing starts, capacity utilization, Cushing crude oil inventories and US Strategic Petroleum Reserve stocks |
| **Rates & Sovereign Yields** | Effective federal funds rate, government bond yields across 37 maturities from one month to 50 years |
| **Bitcoin On-Chain Data** | Share of BTC dormant for at least a year, coin days destroyed, BTC supply in profit and loss |
| **Crypto Derivatives & Sentiment** | Open interest in USD, top traders’ long/short ratios by account and position size, Bitcoin dominance and the Crypto Fear & Greed Index |

**1,577 indicators support historical queries**. News, calendars and holdings lists are separate collections. Coverage varies by security, country and date. [See data coverage](https://docs.ainvest.com/docs/financial-data-mcp/coverage).

## Apple earnings bridge

> Apple's net income rose 86% year over year in Q4 FY2025. How much of that increase came from operations?

Only **22.3%** of the $12.73 billion increase came from higher operating income. Lower income tax expense accounted for **74.9%**. Apple had recorded a [one-time tax charge in the prior-year quarter](https://www.apple.com/newsroom/2025/10/apple-reports-fourth-quarter-results/).

| [Apple (AAPL)](https://www.ainvest.com/stocks/NASDAQ-AAPL/) · USD millions | Q4 FY2024 | Q4 FY2025 | YoY |
| --- | ---: | ---: | ---: |
| Net sales | 94,930 | 102,466 | +7.9% |
| Operating income | 29,591 | 32,427 | +9.6% |
| Income before taxes | 29,610 | 32,804 | +10.8% |
| Income tax expense | 14,874 | 5,338 | −64.1% |
| Net income | 14,736 | 27,466 | +86.4% |

Other pretax income contributed the remaining $358 million. For a forecast, consider the 9.6% rise in operating income separately from the change in taxes.

### Run the example

The calculation uses [Apple’s quarterly statements, page 1](https://www.apple.com/newsroom/pdfs/fy2025-q4/FY25_Q4_Consolidated_Financial_Statements.pdf). Run it offline in Python 3.8 or later.

```python
# Apple fiscal fourth quarters, USD millions
net_income_change = 27_466 - 14_736
operating_change = 32_427 - 29_591
other_change = (32_804 - 32_427) - (29_610 - 29_591)
tax_savings = 14_874 - 5_338

assert operating_change + other_change + tax_savings == net_income_change
for item, amount in [
    ("Operating income", operating_change),
    ("Other pretax income", other_change),
    ("Lower tax expense", tax_savings),
]:
    print(f"{item}: {amount / net_income_change:.1%}")
```

## Research examples

| Task | Question |
| --- | --- |
| AInvest scores | Which of AAPL, MSFT and NVDA has the biggest gap between its fundamental and sentiment scores? What do the five fundamental components tell us? |
| Earnings surprises | In which of the last four quarters did Microsoft beat consensus EPS but miss the revenue estimate? |
| Insider trading | For the latest Form 4 trades available for NVDA, group purchases and sales by insider. Show the transaction dates, shares and prices. |
| IPO terms | Compare the final offer price and shares offered with reported IPO proceeds. Can the overallotment explain any difference? |
| Capital returns | For Apple and Microsoft, compare dividend payout ratios and buyback yields. Which returned more cash through repurchases in the latest common fiscal year? |
| Capital spending | For Meta and Alphabet, how much of the increase in operating cash flow went back into capex over the past four quarters? |
| Portfolio exposure | I hold 30% in QQQ, 5% in NVDA and the rest in cash. Does my total NVIDIA exposure exceed 8%? |
| Relative valuation | What premium or discount does Apple trade at versus Microsoft on trailing earnings? Do ROE and operating margin rank the two firms the same way? |
| Rates | Did the US 2s10s curve steepen over the past month? How much of the move came from each maturity? |
| Earnings prep | Ahead of NVIDIA's next release, did receivables or inventory grow materially faster than sales? What would you ask management? |
| Bitcoin | What share of tracked BTC supply is underwater, and how has that changed in 30 days? |

## MCP tools

Use `metrics_search` to check a field's definition, unit and historical coverage. Pass its ID to `metrics_query` to retrieve observations for one or more securities.

To compare Apple and Microsoft on trailing P/E, ROE and operating margin, use these `tools/call` parameters.

```json
{
  "name": "metrics_query",
  "arguments": {
    "symbols": ["AAPL", "MSFT"],
    "metrics": [
      "price_to_earnings_ratio_ttm",
      "return_on_equity_ttm",
      "operating_profit_margin_ttm"
    ]
  }
}
```

For lists and events, pass a collection ID in the same `metrics` array.

| Collection | ID |
| --- | --- |
| Insider transactions | `insider_trades` |
| Corporate actions and market events | `market_calendar` |
| News | `company_news` |
| ETF constituents | `etf_holdings` |
| ETF allocation | `etf_allocation` |
| Related ETFs | `etf_related` |
| Security lookup | `symbol_search` |

For `market_calendar`, set `kind` to `earnings`, `economic`, `dividend`, `split` or `ipo`. This example requests stock split events for NVIDIA in 2024.

```json
{
  "name": "metrics_query",
  "arguments": {
    "metrics": ["market_calendar"],
    "kind": "split",
    "symbols": ["NVDA"],
    "time_range": {"from": "2024-01-01", "to": "2024-12-31"}
  }
}
```

[Full MCP tool reference](https://docs.ainvest.com/docs/financial-data-mcp/tools)

## Frequently asked questions

<details>
<summary>Can I use this for a historical backtest?</summary>

The catalog distinguishes time series from snapshots. A time series alone does not establish when a figure became public or whether it was later revised. Check publication dates and revision history before using a series in a backtest.

</details>

<details>
<summary>Can I compare an AInvest score with an analyst estimate?</summary>

AInvest's 0–10 scores describe a stock today. Analyst EPS and revenue estimates refer to a particular reporting period. For an earnings surprise, compare the reported value with the estimate for that quarter and verify when the estimate was recorded.

</details>

<details>
<summary>What happens if a field is missing?</summary>

Check the metric ID, instrument and fiscal period. A request can return some fields and omit others. Keep missing values separate from zero, especially when summing holdings or building a ratio.

</details>

<details>
<summary>Does the server include live quotes or brokerage accounts?</summary>

The server excludes real-time exchange quotes and OHLCV bars. See the security's AInvest page for price details, such as [NVDA](https://www.ainvest.com/stocks/NASDAQ-NVDA/). The server cannot read brokerage positions, place orders or move funds.

</details>

Financial data is for research purposes. Free access does not grant redistribution rights.

## Support

Email [support@ainvest.com](mailto:support@ainvest.com) with your MCP client, the time of the request including time zone, and a redacted example. Omit credentials, account details and OAuth callback URLs.
