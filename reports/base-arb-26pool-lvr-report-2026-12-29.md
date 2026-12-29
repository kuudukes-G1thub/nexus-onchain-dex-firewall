# Base & Arbitrum 26-Pool DEX Liquidity Report: Fee APR vs. LVR/IL Toxicity

**Snapshot:** `2026-12-26 21:00Z` to `2026-12-29 06:49Z` (**57.8 hours** · **211,778 ticks** · **85,797 swaps** · **$54,034,057 volume**)  
**Data Source:** 100% permissionless Base & Arbitrum EVM RPC state (`https://data.kuudukesweb3.com/v1/pool-regime`).

| Pool | Chain | DEX | Fee | Span Vol ($) | Swaps | Whales >=$25k | 1x Fee APR | 1x LVR APR | +/-5% Net APR | Live Verdict |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `ARB_UNI3_ETH_500` | arb | uniswap_v3 | 5.0bp | $29,370,732 | 30,582 | 27 | 0.55% | 0.09% | 18.5% | `DEPLOY_NARROW` |
| `ARB_UNI3_WBTC_500` | arb | uniswap_v3 | 5.0bp | $10,423,224 | 16,543 | 0 | 0.28% | 0.03% | 9.8% | `WIDEN_RANGE` |
| `BASE_UNI3_ETH_500` | base | uniswap_v3 | 5.0bp | $5,044,352 | 8,861 | 2 | 0.23% | 0.14% | 3.7% | `WIDEN_RANGE` |
| `BASE_UNI3_CBBTC_500` | base | uniswap_v3 | 5.0bp | $4,194,796 | 5,922 | 0 | 0.02% | 0.04% | -0.9% | `PULL_LP_TOXIC` |
| `BASE_AERO_ETH_CL100` | base | aerodrome | 4.3bp | $2,885,311 | 12,835 | 0 | 0.72% | 0.79% | -2.8% | `WIDEN_RANGE` |
| `ARB_UNI3_ARB_WETH` | arb | uniswap_v3 | 5.0bp | $1,345,023 | 5,509 | 0 | 1.82% | 0.95% | 34.7% | `DEPLOY_NARROW` |
| `BASE_AERO_CBBTC_100` | base | aerodrome | 4.3bp | $295,060 | 2,151 | 0 | 0.0% | 0.04% | -1.6% | `LOW_VOLUME` |
| `ARB_UNI3_PENDLE_WETH` | arb | uniswap_v3 | 30.0bp | $156,526 | 1,181 | 0 | 5.54% | 0.0% | 221.8% | `DEPLOY_NARROW` |
| `ARB_UNI3_UNI_WETH` | arb | uniswap_v3 | 30.0bp | $88,040 | 546 | 0 | 0.0% | 0.0% | -0.0% | `LOW_VOLUME` |
| `ARB_UNI3_ARB_USDC` | arb | uniswap_v3 | 30.0bp | $73,278 | 947 | 0 | 0.0% | 0.0% | 0.0% | `LOW_VOLUME` |
| `ARB_UNI3_GMX_WETH` | arb | uniswap_v3 | 30.0bp | $56,057 | 502 | 0 | 5.62% | 1.27% | 174.1% | `DEPLOY_NARROW` |
| `ARB_UNI3_LINK_WETH` | arb | uniswap_v3 | 30.0bp | $54,737 | 136 | 0 | 0.0% | 0.0% | 0.0% | `LOW_VOLUME` |
| `ARB_UNI3_WSTETH_WETH` | arb | uniswap_v3 | 1.0bp | $45,472 | 65 | 0 | 0.0% | 0.0% | 0.0% | `LOW_VOLUME` |
| `BASE_AERO_VIRTUAL_WETH` | base | aerodrome | 6.0bp | $675 | 5 | 0 | 0.7% | 2.11% | -56.4% | `PULL_LP_TOXIC` |
| `BASE_UNI3_VIRTUAL_WETH` | base | uniswap_v3 | 5.0bp | $601 | 6 | 0 | 0.81% | 2.48% | -67.0% | `LOW_VOLUME` |
| `BASE_UNI3_AERO_USDC` | base | uniswap_v3 | 5.0bp | $123 | 5 | 0 | 0.2% | 0.14% | 2.3% | `LOW_VOLUME` |
| `BASE_UNI3_WSTETH_WETH` | base | uniswap_v3 | 1.0bp | $50 | 1 | 0 | 0.0% | 0.0% | -0.0% | `LOW_VOLUME` |
| `BASE_UNI3_AERO_WETH` | base | uniswap_v3 | 30.0bp | $0 | 0 | 0 | 0.0% | 0.0% | 0.0% | `LOW_VOLUME` |
| `BASE_AERO_AERO_WETH` | base | aerodrome | 30.1bp | $0 | 0 | 0 | 0.0% | 0.0% | 0.0% | `LOW_VOLUME` |
| `BASE_AERO_BRETT_WETH` | base | aerodrome | 40.4bp | $0 | 0 | 0 | 0.0% | 1.97% | -78.9% | `LOW_VOLUME` |
| `BASE_UNI3_BRETT_WETH` | base | uniswap_v3 | 30.0bp | $0 | 0 | 0 | 0.0% | 1.99% | -79.7% | `LOW_VOLUME` |
| `BASE_UNI3_DEGEN_WETH` | base | uniswap_v3 | 30.0bp | $0 | 0 | 0 | 0.0% | 0.0% | -0.0% | `LOW_VOLUME` |
| `BASE_AERO_DEGEN_WETH` | base | aerodrome | 24.0bp | $0 | 0 | 0 | 0.0% | 0.0% | 0.0% | `LOW_VOLUME` |
| `BASE_AERO_AIXBT_WETH` | base | aerodrome | 26.0bp | $0 | 0 | 0 | 0.0% | 0.0% | 0.0% | `LOW_VOLUME` |
| `BASE_UNI3_AIXBT_WETH` | base | uniswap_v3 | 100.0bp | $0 | 0 | 0 | 0.0% | 0.0% | 0.0% | `LOW_VOLUME` |
| `BASE_UNI3_CBETH_WETH` | base | uniswap_v3 | 1.0bp | $0 | 0 | 0 | 0.0% | 0.0% | 0.0% | `LOW_VOLUME` |
