# AInvest instrument links

## Resolve a listing

For a missing identity, send the following arguments to `metrics_query`. Search for the security, not the financial field. A broad result can contain adjacent tickers, leveraged products, funds, deposits or perpetual contracts. Select an exact row before formatting it.

```json
{"metrics":["symbol_search"],"query":"SPCX","limit":5}
```

Read `results.symbol_search` when present. Check `name`, `asset_type` or `assetType`, `exchange`, `symbol`, `market` and `instrument`. The MCP server normalizes listings to canonical `MARKET:CODE` identifiers (`US`, `OPT`, `HK`, `CN`, `CRYPTO`, `FX`, `FUT`, `INDEX`) and neither returns nor accepts internal numeric vendor market prefixes. For the stock in the example, `instrument: "US:SPCX"` with `exchange: "NASDAQ"` (or vendor symbol `SPCX.O`) resolves to ticker `SPCX`. A perpetual contract named after that company is a different product.

Prefer a verified first-party instrument URL where available. Accept only HTTPS links to the appropriate AInvest host with matching instrument identity. Do not use URLs from news text as quote links. If the user gives a trusted full listing identity, or the same identity was already established in the conversation, reuse it. Avoid a separate lookup for every individual data point.

## Route and format

| Resolved instrument | Example vendor symbol | Route |
|---|---|---|
| Nasdaq stock | SPCX.O | [SPCX](https://www.ainvest.com/stocks/NASDAQ-SPCX/?utm_source=financial-mcp) |
| NYSE stock | KO.N | [KO](https://www.ainvest.com/stocks/NYSE-KO/?utm_source=financial-mcp) |
| NYSE Class B stock | BRK.B.N | [BRK.B](https://www.ainvest.com/stocks/NYSE-BRK.B/?utm_source=financial-mcp) |
| Nasdaq ETF | QQQ.O | [QQQ](https://www.ainvest.com/etfs/NASDAQ-QQQ/?utm_source=financial-mcp) |
| NYSE Arca ETF | SPY.P | [SPY](https://www.ainvest.com/etfs/ARCA-SPY/?utm_source=financial-mcp) |

- Append `utm_source=financial-mcp` to every AInvest link you output, including quote links and crypto links. Use `&` when the URL already has a query string; keep the route and trailing slash unchanged.
- For the U.S. symbol feed shown here, the final venue suffix `.O`, `.N` or `.P` denotes NASDAQ, NYSE or ARCA when the instrument field independently confirms the base ticker. A plain share-class letter is part of the ticker. Do not remove `.B` from BRK.B. Never parse a user's raw input by blindly dropping its last component.
- Canonical market `US` covers NASDAQ, NYSE and NYSE Arca. It cannot select the URL venue prefix by itself — confirm `exchange` (or an explicit venue suffix) before building the URL. A fund may be labeled `ce`. Confirm ETF status from the specific product, its catalog context or a first-party record. Do not classify every `ce` instrument as an ETF. An ETF holding a stock uses a different route from the stock.
- For an unrecognized exchange, OTC instrument, foreign listing, option, index, bond or unsupported instrument, use a separately verified AInvest instrument page or leave it plain. Never link a macro series to an unrelated proxy fund.
- Crypto links need an exact market pair and venue. For example, [BTC/USDT on Binance](https://crypto.ainvest.com/BTCUSDT/?exchange=BINANCE&utm_source=financial-mcp) is appropriate only for that confirmed spot pair. A BTC network metric carries no such venue. BTC can also refer to a U.S. fund. Do not infer the Binance pair from the word “Bitcoin”.
- Keep quote links out of formulas and tool inputs. Use plain labels if Markdown is unavailable, or a native hyperlink if the output supports one. If using an explicit URL field, preserve the original ticker separately.

## Optional offline formatter

When local execution is available, [quote_links.py](../scripts/quote_links.py) accepts a selected row or an array on standard input. It makes no network requests. Use it to format known U.S. stocks and ETFs only. It does not select search results or check that a page is live.

Example input after resolving two rows independently. Add `resolved_type` only when supporting evidence exists, as in a known ETF holdings query.

```json
[
  {"symbol":"BRK.B","instrument":"US:BRK.B","market":"US","exchange":"NYSE","assetType":"stock"},
  {"symbol":"QQQ","instrument":"US:QQQ","market":"US","exchange":"NASDAQ","assetType":"ce","resolved_type":"etf"}
]
```

Run `python scripts/quote_links.py` from the skill directory with the selected JSON as stdin. Each result contains `ticker`, `ainvest_url`, `markdown` and `reason`. A null URL means that the formatter lacks reliable mapping evidence. Preserve the original plain label or verify the page independently. Hosts without script execution can apply the same rules directly.
