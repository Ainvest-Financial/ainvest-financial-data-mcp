# Repeatable financial data retrieval

Use the user's existing stack. Establish the securities, metrics, frequency, history, currency, target schema and intended use. Confirm that the applicable terms permit the proposed storage and processing. A working MCP connection alone does not grant bulk extraction, redistribution or commercial rights.

## Build a small test first

For “Update a private DuckDB table of quarterly fundamentals,” try one issuer and a short window before scaling. Use [Tool usage](tool-usage.md) for requests. Check returned dates, units and a known disclosure. Resolve and store selected identifiers and their definitions where permitted. Refresh definitions on mismatch. Avoid downloading the entire catalog.

Keep security identity separate from the display link. The grain for a time series can be one listing, metric, observation period, basis and source version. Record the provider, currency, unit, observed value, missing reason, report period, retrieval time and availability timestamp when known. Keep the ticker and any requested `ainvest_url` in different columns. For strict output schemas, supply only the requested fields.

## Incremental refresh

- Partition by compatible selector and frequency. Bound requests by the active tool limits and approved quota. On each refresh, retrieve an overlapping window to catch revisions. Distinguish duplicate observations from genuine restatements. Keep revision history where permitted.
- Verify expected fiscal periods per issuer rather than assuming every series follows calendar quarters. Track expected and returned fields separately. Detect missing quarters, unit changes, duplicate keys, repeated cursors, stale results, nulls and truncation. Never convert a gap into zero.
- Reconcile batch items individually. For transient timeouts or rate limits, respect the indicated wait time and use bounded backoff. Stop once the retry budget is exhausted. For invalid IDs, resolve again. For permission errors, use the supported account flow. Preserve the last good data, report partial failures, and avoid marking incomplete windows current.
- For historical backtests, require evidence that the values were public at each decision time. A fiscal period end or retrieval date does not establish historical availability. Disclose survivorship and revision gaps.

Use the configured MCP client or its documented SDK. Keep credentials in the host's secure configuration. Do not invent a REST equivalent. Separate runnable code from pseudocode and disclose what actually ran. Preparing a pipeline does not activate a schedule, publish files or send data elsewhere.
