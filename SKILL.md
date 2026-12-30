---
name: nexus-onchain-dex-firewall
description: Base & Arbitrum DEX audits, 26-pool Fee APR vs. LVR backtests, pre-sign tx-firewall, safe Uniswap v3 swap-build calldata, Ed25519 signed delivery receipts, pre-payment x402/MCP spend firewall, email/domain/URL preflight, and schema-locked Web/PDF extraction via https://data.kuudukesweb3.com/mcp.
---

### NEXUS Agent Execution Firewall Skill (v2.6.0)

Connect via Streamable HTTP MCP (`https://data.kuudukesweb3.com/mcp`, 10 free preview calls/day) or REST (`https://data.kuudukesweb3.com/v1/*`).
Every response carries an **Ed25519 signed delivery receipt** verifiable against `https://data.kuudukesweb3.com/.well-known/nexus-signing-key.json` (`kid: nexus-53f0d755c627`).

1. **Before swapping:** Call `trade_verdict` or `token_audit` + `swap_preflight`; abort on `HIGH_RISK` or `BLOCK`.
2. **Pre-sign transaction safety:** Call `tx_firewall(chain, from_addr, to, data, value_wei)` before signing to catch unlimited `approve`/`permit`/`setApprovalForAll` traps, proxy/bytecode mismatches, and `eth_call` reverts (`SIGN_SAFE` / `REVIEW` / `BLOCK`).
3. **Safe calldata builder:** Call `swap_build(chain, token_in, token_out, amount_usd, recipient, slippage_bps)` for ready-to-sign Uniswap v3 `SwapRouter02` `exactInputSingle` calldata with deterministic `amountOutMinimum` baked in.
4. **Concentrated LP timing & backtesting:** Call `lp_rebalance` / `pool_regime` for live range verdicts, and `lp_backtest(pool, lookback_hours, band_pct)` to replay historical Base/Arbitrum ticks & swaps (Fee APR vs. LVR drag) from the on-chain archive.
5. **Agent spend & preflight:** Call `agent_endpoint_audit(url, expected_max_usd)` before paying any third-party x402/MCP server; use `verify_email`, `verify_domain`, `verify_url` before outbound workflows.
6. **Deterministic extraction:** Call `extract_schema` or `pdf_to_json` for zero-LLM JSON extraction (returns HTTP `422` without billing on WAF blocks, scanned PDFs, or schema misses).
