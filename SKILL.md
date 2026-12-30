---
name: nexus-onchain-dex-firewall
description: Base & Arbitrum DEX safety audits, 26-pool LVR telemetry, pre-payment x402/MCP spend firewall, email/domain/URL preflight, and fail-closed schema-locked Web & PDF JSON extraction via https://data.kuudukesweb3.com/mcp.
---
# NEXUS Agent Execution Firewall Skill (v2.5.0)
Connect via Streamable HTTP MCP (`https://data.kuudukesweb3.com/mcp`, 10 free preview calls/day) or REST (`https://data.kuudukesweb3.com/v1/*`).
1. Call `trade_verdict` or `token_audit` + `swap_preflight` before swapping Base/Arbitrum tokens; abort on `HIGH_RISK` or `BLOCK`.
2. Call `lp_rebalance` / `pool_regime` before deploying or tightening V3/CL concentrated LP ranges (`DEPLOY_NARROW` / `WIDEN_RANGE` / `PULL_LP_TOXIC`).
3. Call `agent_endpoint_audit(url, expected_max_usd)` before paying any third-party x402/MCP endpoint; abort on `BLOCK` or `DEAD`.
4. Call `verify_email` / `verify_domain` / `verify_url` before outbound workflows or web fetches.
5. Call `extract_schema(url, schema)` or `pdf_to_json(url|pdf_base64, schema)` for deterministic zero-LLM JSON extraction (returns HTTP 422 without billing on WAF blocks, scanned PDFs, or schema misses).
