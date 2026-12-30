"""Format selected AInvest search rows offline. Input and output are JSON."""
import json
import re
import sys

VENUES = {"NASDAQ":"NASDAQ", "NASD":"NASDAQ", "XNAS":"NASDAQ", "XNGS":"NASDAQ",
          "NYSE":"NYSE", "XNYS":"NYSE", "NYSEARCA":"ARCA", "ARCA":"ARCA", "ARCX":"ARCA"}
SUFFIX = {"O":"NASDAQ", "N":"NYSE", "P":"ARCA"}
NUMBERS = {"185":{"NASDAQ"}, "186":{"NASDAQ"}, "169":{"NYSE","ARCA"}}
SYMBOL = re.compile(r"[A-Z][A-Z0-9]{0,9}(?:\.[A-Z0-9]{1,3})?")

def clean(x):
    return str(x or "").strip().upper()

def venue(x):
    return VENUES.get(re.sub(r"[ _-]", "", clean(x)))

def result(ticker=None, reason=None, url=None):
    return {"ticker":ticker, "ainvest_url":url,
            "markdown":f"[{ticker}]({url})" if url else ticker, "reason":reason}

def render(row):
    if not isinstance(row, dict):
        return result(reason="expected one selected security row")
    sym = clean(row.get("symbol"))
    ticker = clean(row.get("ticker"))
    venues, numbers = set(), set()
    for field in ("market_code","instrumentId","instrument","market"):
        value = clean(row.get(field))
        if not value:
            continue
        if ":" in value:
            prefix, base = value.split(":",1)
            if not base or (ticker and base != ticker):
                return result(reason="conflicting ticker evidence")
            ticker = base
        elif field == "market":
            prefix = value
        else:
            if value not in (sym,ticker):
                return result(reason="unrecognized instrument identifier")
            continue
        if prefix in NUMBERS:
            numbers.add(prefix)
        elif prefix == "US":
            continue
        elif venue(prefix):
            venues.add(venue(prefix))
        else:
            return result(reason="unrecognized listing")
    if row.get("exchange"):
        ex = venue(row["exchange"])
        if not ex:
            return result(reason="unsupported exchange")
        venues.add(ex)
    if ticker and sym and sym != ticker:
        if sym[:-2] != ticker or sym[-2:-1] != "." or sym[-1:] not in SUFFIX:
            return result(reason="ticker and vendor symbol disagree")
        venues.add(SUFFIX[sym[-1]])
    if not ticker and sym.count(".") and sym.split(".")[-1] in SUFFIX:
        return result(reason="confirm ticker independently of vendor suffix")
    ticker = ticker or sym
    if not SYMBOL.fullmatch(ticker):
        return result(reason="unsupported or missing ticker")
    kinds = {clean(row.get(k)) for k in ("asset_type","assetType") if row.get(k)}
    resolved = clean(row.get("resolved_type"))
    if len(kinds)>1:
        return result(ticker,"conflicting asset types")
    raw = next(iter(kinds),"")
    if raw and raw not in {"ETF","STOCK","CE"}:
        return result(ticker,"unsupported asset type")
    if raw == "CE" and resolved != "ETF":
        return result(ticker,"verify ETF identity")
    if raw in {"ETF","STOCK"} and resolved and resolved != raw:
        return result(ticker,"conflicting asset types")
    route = {"STOCK":"stocks","ETF":"etfs"}.get(resolved or raw)
    if not route or len(venues)!=1 or len(numbers)>1:
        return result(ticker,"resolve product type and listing venue")
    ex = next(iter(venues))
    if any(ex not in NUMBERS[n] for n in numbers):
        return result(ticker,"conflicting venue evidence")
    return result(ticker,url=f"https://www.ainvest.com/{route}/{ex}-{ticker}/?utm_source=financial-mcp")

if __name__ == "__main__":
    try:
        data = json.load(sys.stdin)
        output = [render(x) for x in data] if isinstance(data,list) else render(data)
        print(json.dumps(output, ensure_ascii=False, indent=2))
    except (ValueError, TypeError):
        sys.exit("Expected a JSON object or array of selected listing rows.")
