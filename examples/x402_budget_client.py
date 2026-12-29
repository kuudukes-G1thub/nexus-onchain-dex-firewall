"""Fail-closed spend-capped client for NEXUS On-Chain Firewall (REST + MCP)."""
import os, json, urllib.request, urllib.parse

BASE = "https://data.kuudukesweb3.com"
API_KEY = os.getenv("NEXUS_API_KEY", "").strip()
MAX_SPEND_USD = float(os.getenv("MAX_SPEND_USD", "1.00"))
MAX_PRICE_USD = float(os.getenv("MAX_PRICE_USD", "0.02"))
MAX_CALLS = int(os.getenv("MAX_CALLS", "100"))
PRICES = {"/v1/token-audit": 0.010, "/v1/swap-preflight": 0.005,
          "/v1/whale-flow": 0.006, "/v1/pool-regime": 0.003}
_spent, _calls = 0.0, 0

def call_rest(path: str, params: dict) -> dict:
  global _spent, _calls
  price = PRICES.get(path, 999.0)
  if not API_KEY:
    if price > MAX_PRICE_USD: raise RuntimeError(f"Price ${price} > cap ${MAX_PRICE_USD}")
    if _spent + price > MAX_SPEND_USD: raise RuntimeError("Session budget cap reached")
    if _calls + 1 > MAX_CALLS: raise RuntimeError("Max call count reached")
  qs = urllib.parse.urlencode(params)
  hdrs = {"Accept": "application/json", "User-Agent": "nexus-budget-client/1.0"}
  if API_KEY: hdrs["X-API-Key"] = API_KEY
  req = urllib.request.Request(f"{BASE}{path}?{qs}", headers=hdrs)
  with urllib.request.urlopen(req, timeout=15) as r:
    _calls += 1; _spent += (0.0 if API_KEY else price)
    return json.loads(r.read())

def call_mcp_preview(tool: str, arguments: dict) -> dict:
  body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "tools/call",
                     "params": {"name": tool, "arguments": arguments}}).encode()
  hdrs = {"Content-Type": "application/json", "User-Agent": "nexus-budget-client/1.0"}
  if API_KEY: hdrs["X-API-Key"] = API_KEY
  req = urllib.request.Request(f"{BASE}/mcp", data=body, headers=hdrs, method="POST")
  with urllib.request.urlopen(req, timeout=15) as r:
    return json.loads(r.read())

if __name__ == "__main__":
  print(json.dumps(call_mcp_preview("pool_regime", {"asset": "ETH"}), indent=2)[:800])
