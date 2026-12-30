# NEXUS Agent Execution Firewall & Utility API (v2.6.0 · MCP + x402)

[![Glama MCP Score](https://glama.ai/mcp/connectors/com.kuudukesweb3.data/nexus-firewall/badges/score.svg)](https://glama.ai/mcp/connectors/com.kuudukesweb3.data/nexus-firewall)

100% permissionless **Base** & **Arbitrum** on-chain execution firewall (**26-pool Fee APR vs. LVR/IL telemetry**), pre-payment **x402/MCP spend firewall**, non-crypto preflight verification, and **fail-closed schema-locked Web & PDF extraction** for autonomous agents.

- **Remote MCP (10 Free Calls/Day, No Signup):** `https://data.kuudukesweb3.com/mcp` (`com.kuudukesweb3.data/nexus-firewall@2.5.0`)
- **Live Interactive JSON Samples & Docs:** [data.kuudukesweb3.com](https://data.kuudukesweb3.com) · [/pricing](https://data.kuudukesweb3.com/pricing) · [/llms-full.txt](https://data.kuudukesweb3.com/llms-full.txt)
- **Live 26-Pool LVR Report:** [reports/base-arb-26pool-lvr-report-2026-12-29.md](reports/base-arb-26pool-lvr-report-2026-12-29.md)

## Quickstart: Claude Desktop / Cursor MCP (Zero Signup)
```json
{"mcpServers": {"nexus-firewall": {"url": "https://data.kuudukesweb3.com/mcp"}}}
```
*Need >10 calls/day?* Add `"headers": {"X-API-Key": "nxs_..."}` from [data.kuudukesweb3.com/buy](https://data.kuudukesweb3.com/buy) (**$19/mo Starter 1,000/day** or **$49/mo Unlimited Pro**, 0% fee USDC on Base/Arbitrum), or pay per call via **x402** (`$0.002-$0.015` USDC on Base or Arbitrum).

## All 12 Endpoints & MCP Tools (v2.6.0)
| Route / MCP Tool | x402 Price | Output |
| :--- | :---: | :--- |
| `GET /v1/token-audit` (`token_audit`) | `$0.010` | ERC-20 bytecode/proxy flags, round-trip sell sim, `$1k/$10k/$50k` slippage, `SAFE`/`HIGH_RISK` |
| `GET /v1/swap-preflight` (`swap_preflight`) | `$0.005` | Aerodrome + Uniswap v3 QuoterV2 routing, bps impact, toxic whale check, `EXECUTE`/`SPLIT_ORDER`/`WAIT` |
| `GET /v1/whale-flow` (`whale_flow`) | `$0.006` | Rolling 15m on-chain DEX swap buy/sell USD, imbalance (`-1..+1`), `>=$25k` whale prints |
| `GET /v1/pool-regime` (`pool_regime`) | `$0.003` | 26-pool Fee APR vs. LVR/IL toxicity (`DEPLOY_NARROW`/`WIDEN_RANGE`/`PULL_LP_TOXIC`) & spreads |
| `GET /v1/verdict` (`trade_verdict`) | `$0.015` | Unified `ALLOW`/`SPLIT`/`WAIT`/`BLOCK` trade verdict fusing audit, quote, whale flow & vol |
| `GET /v1/lp-rebalance` (`lp_rebalance`) | `$0.005` | 26-pool LP rebalance decision & recommended band width |
| `GET /v1/agent-endpoint-audit` (`agent_endpoint_audit`) | `$0.008` | **Spend Firewall:** SSRF-safe pre-payment x402/MCP security, SIWx & budget audit (`SAFE_TO_PAY`/`BLOCK`) |
| `GET /v1/verify-email` (`verify_email`) | `$0.003` | Non-crypto email preflight: syntax, disposable/role flags, typo check & live DNS MX |
| `GET /v1/verify-domain` (`verify_domain`) | `$0.003` | Non-crypto domain hygiene: DNS A/AAAA/MX/NS, SPF/DMARC, TLS expiry & parked check |
| `GET /v1/verify-url` (`verify_url`) | `$0.002` | Non-crypto SSRF-safe URL preflight: HTTP status, redirect chain, canonical, title & TLS |
| `POST /v1/extract-schema` (`extract_schema`) | `$0.008` | Deterministic schema-locked web extraction (zero LLM, **fail-closed HTTP 422** on WAF/schema miss) |
| `POST /v1/pdf-to-json` (`pdf_to_json`) | `$0.012` | Deterministic PDF text, tables & optional JSON Schema extraction (**fail-closed HTTP 422** on scanned PDFs) |

## Fail-Closed Spend-Capped Client
See [`examples/x402_budget_client.py`](examples/x402_budget_client.py) (enforces hard `MAX_SPEND_USD`, `MAX_PRICE_USD`, and `MAX_CALLS` caps so an agent can never overspend) and [`SKILL.md`](SKILL.md).

### New in v2.6.0 (15 Tools + Ed25519 Signed Receipts)
- `GET /v1/lp-backtest` (`$0.05`) / `lp_backtest`: Historical Base/Arbitrum Fee APR vs. LVR replay across 26 tracked pools.
- `POST /v1/tx-firewall` (`$0.015`) / `tx_firewall`: Pre-sign EVM calldata decode, unlimited-approval trap detection, proxy/bytecode & `eth_call` sim.
- `POST /v1/swap-build` (`$0.015`) / `swap_build`: Ready-to-sign Uniswap v3 `SwapRouter02` calldata with safety gate & `amountOutMinimum` slippage guard.
- **Ed25519 Delivery Receipts:** All MCP `tools/call` & v2.6.0 REST responses include a SHA-256 payload hash + Ed25519 signature (`/.well-known/nexus-signing-key.json`).
