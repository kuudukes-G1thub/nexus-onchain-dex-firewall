---
name: nexus-onchain-dex-firewall
description: Pre-trade Base and Arbitrum ERC-20 token safety audit, multi-DEX swap preflight, 15m whale-flow toxicity, and 26-pool Fee APR vs LVR/IL regime checks via https://data.kuudukesweb3.com/mcp.
---
# NEXUS On-Chain DEX Firewall Skill
Connect via Streamable HTTP MCP (`https://data.kuudukesweb3.com/mcp`, 10 free preview calls/day) or REST (`https://data.kuudukesweb3.com/v1/*`).
1. Always call `token_audit(chain, token)` before swapping unknown Base/Arbitrum tokens; abort on `HIGH_RISK`.
2. Call `swap_preflight(chain, token_in, token_out, amount_usd)` to verify Aerodrome vs Uniswap v3 impact and toxic whale flow (`EXECUTE` / `SPLIT_ORDER` / `WAIT_TOXIC_FLOW`).
3. Call `pool_regime(asset)` before deploying or tightening V3/CL concentrated LP ranges (`DEPLOY_NARROW` / `WIDEN_RANGE` / `PULL_LP_TOXIC`).
