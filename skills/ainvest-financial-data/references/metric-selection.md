# Metric selection and comparability

| User intent | Select | Guard against |
|---|---|---|
| Last quarter's sales | Most recent reported single-quarter revenue | TTM revenue, fiscal year totals, quarter-to-date estimates |
| Annual growth | Two comparable fiscal years or a documented annual growth field | A rolling 12-month growth rate silently substituted |
| Earnings beat | Actual and pre-release consensus on the same fiscal period and adjusted or GAAP basis | Pairing current estimates with historical actuals |
| P/E and ROE | Trailing ratios on a consistent basis unless otherwise requested | Substituting forward earnings or latest-quarter annualization |
| Cash generation | Operating cash flow, capital spending, free cash flow and the relevant definition | Free cash flow to the firm compared with a different cash-flow definition |
| ETF costs and concentration | Expense ratio, holdings weights, reporting date and coverage | Equating a top-ten list with a complete portfolio |
| Yield | Resolve the instrument, country, maturity and observation date | Confusing a sovereign yield with a stock dividend yield |

## Period and calculation rules

- Label fiscal years, quarter ends and actual disclosure dates separately. A history window is not proof of point-in-time availability. If comparing companies with different year ends, align calendar windows or show both fiscal labels and end dates.
- Revenue and cash flows are flows. Convert cumulative flows to standalone quarters only with matching year-to-date inputs from the same fiscal year, accounting basis and revision. Q4 can be derived from full year less nine months under those conditions. Never difference balance-sheet snapshots or cumulative EPS to obtain quarterly EPS.
- Prefer a compatible precomputed metric. Label a derived result, inputs and any sign convention. A conventional FCF calculation subtracts a positive capital-spending amount from cash from operations. For a signed cash outflow already negative, add it instead. Do not silently switch definitions.
- Keep the native currency and magnitude from `units[metric]` (and the top-level `currencies` map when `currency` is `"local"` in a multi-currency query). A field with `unit: "percent"` is already in percentage points (`5` means `5%`); do not scale it a second time. A field with `unit: "ratio"` is a multiple (e.g., `25x`).
- For growth on a positive baseline, use (current / prior − 1) × 100. A zero or negative base can make percentage growth misleading. Report absolute change and explain a sign reversal. Show margin changes in percentage points. Flag a non-meaningful P/E if earnings are zero or negative.
- An estimate requires a timestamp and definition for a historical surprise claim. If those are missing, report the observed figures separately. Never infer a historical consensus vintage from the current time series.
- For scoring or ratings, identify the provider and methodology where supplied. Keep proprietary scores distinct from independently reported financial figures.
