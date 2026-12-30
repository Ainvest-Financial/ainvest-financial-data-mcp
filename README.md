<p align="center">
  <a href="https://www.ainvest.com/?utm_source=financial-mcp">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/ainvest-white.svg">
      <img src="assets/ainvest.svg" alt="AInvest" width="304">
    </picture>
  </a>
</p>

# AInvest Financial Data MCP & Agent Skill

[AInvest](https://www.ainvest.com/?utm_source=financial-mcp) gives AI assistants read-only access to **1,800+ financial indicators** across US stocks, ETFs, macroeconomics, government bonds, and crypto, paired with an [agent research skill](skills/ainvest-financial-data/SKILL.md) that guides metric selection, fiscal-period alignment, and source attribution.

[Installation](#installation) · [Data coverage](#data-coverage) · [MCP tools](#mcp-tools) · [Research examples](#research-examples) · [Apple earnings bridge](#apple-earnings-bridge) · [FAQ](#faq)

---

## Overview

This repository distributes the remote MCP connection and research skill with **no local server or build required**:

| Component | Identifier | Purpose |
| --- | --- | --- |
| **Remote MCP server** | `ainvest-financial-data` | Read-only Streamable HTTP endpoint at `https://open.ainvest.com/mcp` with OAuth |
| **Research skill** | `ainvest-financial-data` | Guides metric lookup, period alignment, quote/news linking, and citations |
| **Plugin marketplace** | `ainvest` | Bundles both components for Claude Code and Codex CLI |

- **Access:** Free with an AInvest account (`tools/call` rate limits apply: 20 requests/minute and 300 requests/hour per caller). Authenticate via OAuth in your client.
- **Scope:** Read-only research data. Excludes real-time exchange quotes, OHLCV bars, order placement, and private brokerage accounts.

---

## Installation

Choose the setup that matches your client. For local checkouts, existing-setup reuse, or client-specific details, see [INSTALL.md](INSTALL.md).

### Full plugin (MCP + Skill)

Recommended for new setups. Each plugin installs both the MCP connection and the research skill.

**Claude Code** (2.1.275+) — Run inside Claude Code, then open `/mcp` to sign in:

```text
/plugin install ainvest-financial-data --marketplace Ainvest-Financial/ainvest-financial-data-mcp
```

**Codex CLI** — Run in your terminal, then start a new session:

```sh
codex plugin marketplace add Ainvest-Financial/ainvest-financial-data-mcp
codex plugin add ainvest-financial-data@ainvest
codex mcp login ainvest-financial-data
```

### MCP connection only

Use these buttons to add the data connection alone. If your client supports skills, you can [add the skill separately](INSTALL.md#install-the-skill-separately).

[![Add to Grok Build](assets/add-to-grok-build.svg)](https://cursor.com/en/install-mcp?name=ainvest-financial-data&config=eyJ1cmwiOiJodHRwczovL29wZW4uYWludmVzdC5jb20vbWNwIiwiaGVhZGVycyI6eyJYLU1DUC1DaGFubmVsIjoiZ2l0aHViIn19) [![Add to VS Code](assets/add-to-vscode.svg)](https://vscode.dev/redirect/mcp/install?name=ainvest-financial-data&config=%7B%22type%22%3A%22http%22%2C%22url%22%3A%22https%3A%2F%2Fopen.ainvest.com%2Fmcp%22%2C%22headers%22%3A%7B%22X-MCP-Channel%22%3A%22github%22%7D%7D)

For manual setup, configure `ainvest-financial-data` at `https://open.ainvest.com/mcp` using Streamable HTTP and OAuth, and add the header `X-MCP-Channel: github` when your client supports custom headers. Existing configs using the legacy name `ainvest-finance-data` can be reused as-is. See [client-specific instructions](INSTALL.md#mcp-connection-only) or the [AInvest setup guide](https://docs.ainvest.com/docs/financial-data-mcp).

### Install via your agent

Paste this prompt into any client that can read GitHub and manage its settings:

```text
Install AInvest Financial Data for my current client from
https://github.com/Ainvest-Financial/ainvest-financial-data-mcp

Follow INSTALL.md. Set up the MCP connection and research skill where supported.
Reuse existing connections and preserve my settings. Guide me through OAuth.
Verify the skill and tools, then query Apple's latest reported quarterly gross
margin. Show the fiscal quarter, percentage, metric ID and source.
```

### Verify your installation

Already connected? Run this prompt (see [INSTALL.md#verify](INSTALL.md#verify) for full verification steps):

> Use AInvest to find Apple's latest reported quarterly gross margin. Show the fiscal quarter, percentage, metric ID and source.

---

## Data Coverage

**1,577 of the 1,800+ indicators support historical queries.** News, calendars, and holdings lists are exposed as separate collections. Coverage varies by security, country, and date ([see full data coverage](https://docs.ainvest.com/docs/financial-data-mcp/coverage)).

### Equities & Fundamentals

| Category | Example metrics and data |
| --- | --- |
| **AInvest Stock Scores** | Overall, fundamental, technical, and sentiment scores, plus separate scores for valuation, financial health, past performance, growth, and dividends |
| **Earnings & Estimates** | Consensus EPS and revenue estimates, reported results, expected and actual release dates, links to original announcements |
| **Valuation** | Forward P/E, fiscal-year highs and lows for P/E and EV/EBITDA, market cap to net current asset value |
| **Financial Statements** | Revenue, deferred revenue, stock-based compensation, operating cash flow, capital expenditures, free cash flow |
| **Growth & Profitability** | Five-year EPS growth (CAGR), return on invested capital, return on equity, operating margin |
| **Working Capital & Debt** | Days sales outstanding, inventory days, net debt to equity, interest coverage |
| **Banking & Insurance** | Net interest income, loan loss provisions, allowance for credit losses, total deposits, insurance service revenue |
| **Company Profiles** | Industry, CEO, employee count, total shares issued, free float |

### Events, Filings & News

| Category | Example metrics and data |
| --- | --- |
| **Insider Trading** | SEC Form 4 purchases and sales by executives and directors, transaction dates, share counts, prices, and summaries by insider |
| **Initial Public Offerings (IPOs)** | Listing dates, final offer prices, shares offered, proceeds, overallotment shares sold, and underwriting fees |
| **Dividends** | Latest ex-dividend date, cash dividend per share, dividend yield, payout ratio, and consecutive years of dividend growth |
| **Share Buybacks** | Cash spent on common stock repurchases and buyback yield |
| **Corporate Actions** | Upcoming and historical dividend and stock split dates |
| **Market Calendars** | Earnings announcements, IPO schedules, and economic releases |
| **Company & Market News** | Recent headlines, company news, and financial news flashes, with article links when available |

### ETFs

| Category | Example metrics and data |
| --- | --- |
| **ETF Holdings & Allocation** | Top holdings and weights, exposure by sector and region, holdings disclosure dates, and related funds |
| **ETF Structure & Flows** | Benchmark, replication strategy, expense ratio, net creations and redemptions, premium or discount to NAV |
| **ETF Scores & Risk** | 30-day score change, explanations for changes in flow and momentum scores, maximum drawdown, Sortino ratio |

### Macroeconomics, Rates & Crypto

| Category | Example metrics and data |
| --- | --- |
| **Inflation & Labor** | Core PCE, five-year inflation expectations, nonfarm payrolls, initial and continuing jobless claims |
| **Economic Activity & Energy** | Single-family housing starts, capacity utilization, Cushing crude oil inventories, and US Strategic Petroleum Reserve stocks |
| **Rates & Sovereign Yields** | Effective federal funds rate, government bond yields across 37 maturities from one month to 50 years |
| **Bitcoin On-Chain Data** | Share of BTC dormant for at least a year, coin days destroyed, BTC supply in profit and loss |
| **Crypto Derivatives & Sentiment** | Open interest in USD, top traders’ long/short ratios by account and position size, Bitcoin dominance, and the Crypto Fear & Greed Index |

---

## MCP Tools

The server exposes two tools. Use `metrics_search` to check a field's definition, structured unit (`currency`/`unit`), and historical coverage, then pass its ID to `metrics_query` to retrieve values. Pass bare tickers by default (`AAPL`, `MSFT`, `BTC`), or canonical `MARKET:CODE` identifiers (`US`, `OPT`, `HK`, `CN`, `CRYPTO`, `FX`, `FUT`, `INDEX` — e.g. `US:RY`, `HK:00700`, `CN:600519`, `CRYPTO:BTC-USD`) for disambiguation or non-US listings.

See the [full MCP tool reference](https://docs.ainvest.com/docs/financial-data-mcp/tools) for complete schemas.

### Query indicators

Compare Apple and Microsoft on trailing P/E, ROE, and operating margin:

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

### Query collections

Pass a collection ID in the same `metrics` array for lists and events:

| Collection | ID |
| --- | --- |
| Insider transactions | `insider_trades` |
| Corporate actions and market events | `market_calendar` |
| News | `company_news` |
| ETF constituents | `etf_holdings` |
| ETF allocation | `etf_allocation` |
| Related ETFs | `etf_related` |
| Security lookup | `symbol_search` |

For `market_calendar`, set `kind` to `earnings`, `economic`, `dividend`, `split`, or `ipo`. Example — NVIDIA stock splits in 2024:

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

---

## Research Examples

Try these questions once connected:

| Area | Task | Example prompt |
| --- | --- | --- |
| Equities | **AInvest scores** | Which of AAPL, MSFT and NVDA has the biggest gap between its fundamental and sentiment scores? What do the five fundamental components tell us? |
| Equities | **Earnings surprises** | In which of the last four quarters did Microsoft beat consensus EPS but miss the revenue estimate? |
| Equities | **Relative valuation** | What premium or discount does Apple trade at versus Microsoft on trailing earnings? Do ROE and operating margin rank the two firms the same way? |
| Equities | **Earnings prep** | Ahead of NVIDIA's next release, did receivables or inventory grow materially faster than sales? What would you ask management? |
| Equities | **Capital spending** | For Meta and Alphabet, how much of the increase in operating cash flow went back into capex over the past four quarters? |
| Corporate actions | **Capital returns** | For Apple and Microsoft, compare dividend payout ratios and buyback yields. Which returned more cash through repurchases in the latest common fiscal year? |
| Corporate actions | **Insider trading** | For the latest Form 4 trades available for NVDA, group purchases and sales by insider. Show the transaction dates, shares and prices. |
| Corporate actions | **IPO terms** | Compare the final offer price and shares offered with reported IPO proceeds. Can the overallotment explain any difference? |
| ETFs | **Portfolio exposure** | I hold 30% in QQQ, 5% in NVDA and the rest in cash. Does my total NVIDIA exposure exceed 8%? |
| Macro & rates | **Rates** | Did the US 2s10s curve steepen over the past month? How much of the move came from each maturity? |
| Crypto | **Bitcoin** | What share of tracked BTC supply is underwater, and how has that changed in 30 days? |

---

## Apple Earnings Bridge

*Offline analysis example based on [Apple’s FY2025 Q4 consolidated statements, page 1](https://www.apple.com/newsroom/pdfs/fy2025-q4/FY25_Q4_Consolidated_Financial_Statements.pdf). This example does not verify live MCP connectivity.*

> Apple's net income rose 86% year over year in Q4 FY2025. How much of that increase came from operations?

Only **22.3%** of the $12.73 billion increase came from higher operating income. Lower income tax expense accounted for **74.9%** — Apple had recorded a [one-time tax charge in the prior-year quarter](https://www.apple.com/newsroom/2025/10/apple-reports-fourth-quarter-results/).

| [Apple (AAPL)](https://www.ainvest.com/stocks/NASDAQ-AAPL/?utm_source=financial-mcp) · USD millions | Q4 FY2024 | Q4 FY2025 | YoY |
| --- | ---: | ---: | ---: |
| Net sales | 94,930 | 102,466 | +7.9% |
| Operating income | 29,591 | 32,427 | +9.6% |
| Income before taxes | 29,610 | 32,804 | +10.8% |
| Income tax expense | 14,874 | 5,338 | −64.1% |
| Net income | 14,736 | 27,466 | +86.4% |

Other pretax income contributed the remaining $358 million. For forecasting, separate the 9.6% rise in operating income from the one-time tax change.

<details>
<summary>Reproduce offline in Python 3.8+</summary>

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

</details>

---

## FAQ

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

The server excludes real-time exchange quotes and OHLCV bars. See the security's AInvest page for price details, such as [NVDA](https://www.ainvest.com/stocks/NASDAQ-NVDA/?utm_source=financial-mcp). The server cannot read brokerage positions, place orders or move funds.

</details>

---

## Support

Financial data is for research purposes. Free access does not grant redistribution rights.

For issues or questions, email [support@ainvest.com](mailto:support@ainvest.com) with:
- Your MCP client
- The time of the request including time zone
- A redacted example (omit credentials, account details, and OAuth callback URLs)
