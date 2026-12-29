# NEXUS On-Chain Execution Firewall (Base & Arbitrum MCP + x402 API)

[![Glama MCP Score](https://glama.ai/mcp/connectors/com.kuudukesweb3.data/nexus-firewall/badges/score.svg)](https://glama.ai/mcp/connectors/com.kuudukesweb3.data/nexus-firewall)

100% permissionless **Base** and **Arbitrum** on-chain execution safety, multi-DEX routing preflight, whale-flow toxicity, and **26-pool Fee APR vs. LVR/IL telemetry** for AI agents and DeFi bots.

- **Remote MCP (10 Free Calls/Day, No Signup):** `https://data.kuudukesweb3.com/mcp` (`com.kuudukesweb3.data/nexus-firewall@2.1.0`)
- **Live Interactive JSON Samples:** [data.kuudukesweb3.com](https://data.kuudukesweb3.com) · [/pricing](https://data.kuudukesweb3.com/pricing) · [/llms-full.txt](https://data.kuudukesweb3.com/llms-full.txt)
- **Live 26-Pool LVR Report:** [reports/base-arb-26pool-lvr-report-2026-12-29.md](reports/base-arb-26pool-lvr-report-2026-12-29.md)

## Quickstart: Claude Desktop / Cursor MCP (Zero Signup)
```json
{"mcpServers": {"nexus-firewall": {"url": "https://data.kuudukesweb3.com/mcp"}}}
```
*Need >10 calls/day?* Add `"headers": {"X-API-Key": "nxs_..."}` from [data.kuudukesweb3.com/buy](https://data.kuudukesweb3.com/buy) (**$19/mo Starter 1,000/day** or **$49/mo Unlimited Pro**, 0% fee USDC on Base/Arbitrum), or pay per call via **x402** (`$0.003–$0.010`).

## Endpoints & MCP Tools
| Route / Tool | x402 Price | Output |
| :--- | :---: | :--- |
| `GET /v1/token-audit` (`token_audit`) | `$0.010` | ERC-20 bytecode/proxy flags, round-trip sell sim, `$1k/$10k/$50k` slippage, `SAFE`/`HIGH_RISK` |
| `GET /v1/swap-preflight` (`swap_preflight`) | `$0.005` | Aerodrome + Uniswap v3 QuoterV2 routing, bps impact, toxic whale check, `EXECUTE`/`SPLIT_ORDER`/`WAIT` |
| `GET /v1/whale-flow` (`whale_flow`) | `$0.006` | Rolling 15m on-chain DEX swap buy/sell USD, imbalance (`-1..+1`), `>=$25k` whale prints |
| `GET /v1/pool-regime` (`pool_regime`) | `$0.003` | 26-pool Fee APR vs. LVR/IL toxicity (`DEPLOY_NARROW`/`WIDEN_RANGE`/`PULL_LP_TOXIC`) & spreads |

## Fail-Closed Spend-Capped Client
See [`examples/x402_budget_client.py`](examples/x402_budget_client.py) (enforces hard `MAX_SPEND_USD`, `MAX_PRICE_USD`, and `MAX_CALLS` caps so an agent can never overspend) and [`SKILL.md`](SKILL.md).
