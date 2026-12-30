# Tool contract and examples

Use the active MCP connection. These JSON blocks show **arguments**, without the outer JSON-RPC envelope. Parse JSON in the MCP text result when the host does not expose a structured object. Treat tool errors, authentication failures and empty business data separately.

## Find an item with metrics_search

```json
{"queries":["quarterly gross margin","gross margin quarterly"],"tags":["stock","financials"],"limit":5}
```

Use one concept per search. Up to 8 variants share a single intent. Up to 5 tags intersect. If overly specific filters miss a valid item, broaden them. The search limit is 1–25, default 8. Check each match's `id`, `name`, `kind`, `summary`, optional `unit`, `entity` and `supports_history`. A search result describes a field, not an observed value.

## Retrieve values with metrics_query

- Select 1–20 metric or collection IDs. Use `symbols` for stocks, ETFs and coin-level metrics, `regions` for economic and yield series, and the returned selector for `chains`, `sectors` or global metrics. Search for a symbol via the collection in [Quote links](quote-links.md).
- Pass bare tickers by default (`AAPL`, `MSFT`, `BTC`). When a bare ticker is ambiguous across markets or targets a non-US listing, pass a case-sensitive canonical `MARKET:CODE` identifier using `US`, `OPT`, `HK`, `CN`, `CRYPTO`, `FX`, `FUT`, or `INDEX` (for example `US:RY`, `US:TpC`, `HK:00700`, `CN:600519`, `CRYPTO:BTC-USD`). Do not pass internal numeric market prefixes such as `185:AAPL`, which fail with `invalid_symbol`.
- A snapshot normally omits `time_range`. A period-specific ID determines the financial basis. A date window alone cannot convert an annual field into a quarterly one.

```json
{"metrics":["price_to_earnings_ratio_ttm","return_on_equity_ttm"],"symbols":["AAPL","MSFT"]}
```

```json
{"metrics":["revenue_quarterly","gross_margin_quarterly","free_cash_flow_fcf_quarterly"],"symbols":["AAPL"],"time_range":{"last":"3y"},"limit":12}
```

For eight quarters, take the latest eight **distinct reported fiscal quarters** within a sufficiently wide retrieval window. Join by period, keep a visible gap for a missing quarter and flag less than eight. Validate the live definition before using a quarterly metric whose summary mentions trailing twelve months.

```json
{"metrics":["10_year_government_bond_yield"],"regions":["US"],"time_range":{"last":"1m"}}
```

Search for “10 year government bond yield” with tag `bond` if needed. Reject hits for dividend yield or treasury stock. A response date alone does not identify the latest observation.

```json
{"metrics":["etf_holdings","etf_expense_ratio"],"symbols":["QQQ"],"limit":5}
```

```json
{"metrics":["company_news"],"symbols":["NVDA"],"limit":3}
```

For one issuer, read `results.NVDA.company_news` (substitute the requested symbol). For market-wide headlines, omit `symbols` and read `results.company_news`. Check each item's `title`, `sourceUrl`, `ts`, `eventId` and `detail`. The observed `ts` is Unix time in milliseconds. Label the timezone if displaying a time. Deduplicate by event ID or exact URL. Multiple issuers can share a story. A stock tag alone does not establish that a story is primarily about that issuer.

Use the item's own `sourceUrl` even when `source` or `detail` is null. Append `utm_source=financial-mcp` to the AInvest `sourceUrl` when linking it. Validate the parsed hostname as `www.ainvest.com` and the path as a specific news item. Reject credentials, deceptive lookalikes and malformed URLs. Do not swap article and wire routes. If `sourceUrl` is external or absent, retain any valid source attribution and follow the fallback rule in SKILL.md. In structured output, use separate fields for the headline, story URL and security URL when the schema permits.

Other collections include `market_calendar` (choose `kind` from earnings, economic, dividend, split or ipo), `insider_trades`, `etf_allocation` and `etf_related`. Use `company_news` once per issuer to preserve attribution. For unrelated queries, use up to 10 independent batch entries with their own `metrics` and selectors.

```json
{"batch":[{"id":"fund","metrics":["etf_expense_ratio"],"symbols":["QQQ"]},{"id":"rates","metrics":["10_year_government_bond_yield"],"regions":["US"],"time_range":{"last":"1m"}}]}
```

## Inspect and recover

- Check HTTP and MCP errors, `ok`, `error.code`, `message`, `hint`, `notes` and `missing`. Inspect each batch item's `response` and the failed count. Valid metrics can succeed alongside unknown ones.
- Snapshots commonly appear under `results[entity][metric]`, series under `series[entity][metric]` with `date`, `value` and optional `fiscal_period`. Structured units appear under `units[metric]` as `{currency?, unit?}` (`unit: "percent"` is already in percentage points, so `5` means `5%`; `unit: "ratio"` is a multiple). In `metrics_search`, dynamic-currency metrics carry `currency: "dynamic"`; in `metrics_query`, the server resolves the entity currency (such as `USD`, `CNY`, `HKD`, `EUR`, `JPY`, `GBP`), or returns `currency: "local"` with a top-level `currencies` map when one query mixes multiple currencies. Collection results may be keyed by entity or collection. Inspect the actual response.
- For series, the observed implementation keeps the most recent 60 points by default and up to 200 per series. On truncation, split into smaller `from` and `to` date ranges (YYYY-MM-DD), deduplicate overlapping boundaries and check both ends. Stop if splitting makes no progress. For news and calendars, use the returned `next_cursor` as `cursor` with the original filters. Stop on a repeated or absent cursor or once the requested coverage is reached.
- For `unknown_metric`, search again. For `invalid_tag`, use the advertised vocabulary. For `missing_metrics`, correct the arguments. For `ambiguous_symbol`, choose the intended canonical `MARKET:CODE` from `error.candidates[]`. For `invalid_symbol`, remove any internal numeric market prefix and verify the listing via `symbol_search`. For HTTP 401, reconnect using the host's sign-in flow. For HTTP 429 / `rate_limited` (`-32005`, default `tools/call` limit of 20 requests/minute and 300 requests/hour per caller; `initialize`, `tools/list`, and `ping` are exempt), wait according to `Retry-After` or `error.data.retry_after_seconds` / `reset_at` before retrying. Report `quota_exceeded`, entitlement restrictions or unavailable upstream data without filling in missing values.
