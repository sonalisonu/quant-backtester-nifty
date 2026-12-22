# Nifty 50 Momentum + Regime Backtester

A transparent, no-lookahead backtester for Nifty 50 that tests a simple idea:
**Stay invested only when trend and momentum agree, otherwise sit in cash.**

Built to demonstrate professional backtesting discipline — transaction costs, slippage, walk-forward validation, and honest reporting of failure modes — not inflated returns.

## Strategy Logic

### V1: MA200 Only (Baseline)
- **Regime Filter:** Price > 200-day Moving Average (MA200)
- **Momentum Filter:** 20-day momentum > 0
- **Position:** 1 if BOTH true, else 0

### V2: MA50 Entry / MA200 Exit (Final)
V1 was too slow to re-enter after crashes. V2 uses hysteresis:

- **If OUT (Cash):** Enter only if Price > MA50 AND Momentum 20d > 0
    - MA50 recovers faster than MA200 after a crash
- **If IN (Invested):** Exit only if Price < MA200
    - Gives the position more room before exiting
- **Execution:** Signal calculated at Day T close, traded at Day T+1 close. `shift(1)` applied to avoid lookahead bias.

This is a state machine, not a simple vectorized rule, because today's position depends on yesterday's position.

## Costs & Assumptions

These are applied on every trade:

- Transaction Cost: 0.05%
- Slippage: 0.05%
- **Total Cost per Trade: 0.10%**
- Trading Days per Year: 252
- Universe: Nifty 50 (`^NSEI` via Yahoo Finance)
- Period: 2018-01-01 to 2025-12-31
- Starting Capital: 100 (indexed)

No leverage. No shorting. Long or Cash only.

## Results: Full Period (2018-2025)

| Metric | Buy & Hold Nifty | V1 - MA200 Only | V2 - MA50 Entry / MA200 Exit |
| :--- | :--- | :--- | :--- |
| Annual Return | 13.11% | 4.62% | 7.71% |
| Annual Volatility | 17.06% | 8.72% | 11.60% |
| Sharpe Ratio | 0.77 | 0.53 | 0.66 |
| Max Drawdown | -38.44% | -13.49% | -18.53% |
| Win Rate (in-market days) | 54.2% | 51.6% | 52.6% |
| Total Trades | - | ~50 | 115 |

### How to read this

V2 cuts max drawdown by more than half vs Buy & Hold (-18.53% vs -38.44%), but gives up return (7.71% vs 13.11%).

This is NOT an alpha strategy. It is a **downside-protection / risk-management strategy**.

## Walk-Forward Validation

To check for overfitting, the strategy was tested on three distinct regimes it was not tuned for:

### Period 1: COVID Crash + Recovery (2020-2021)
| Metric | Buy & Hold | V2 |
| :--- | :--- | :--- |
| Annual Return | 21.08% | 21.77% |
| Sharpe | 0.85 | **1.44** |
| Max Drawdown | -38.44% | **-11.70%** |

**Verdict:** V2 wins. Matched return with far less risk.

### Period 2: Choppy Bear Market (2022)
| Metric | Buy & Hold | V2 |
| :--- | :--- | :--- |
| Annual Return | 5.81% | **-6.59%** |
| Sharpe | 0.34 | **-0.52** |
| Max Drawdown | -16.47% | -14.52% |

**Verdict:** V2 FAILS. 2022 was sideways, not a crash. MA50 whipsawed the strategy in and out, generating excessive trades and costs. This is the key failure mode.

### Period 3: Bull Run (2023-2025)
| Metric | Buy & Hold | V2 |
| :--- | :--- | :--- |
| Annual Return | 12.99% | 7.43% |
| Sharpe | 1.08 | 0.72 |
| Max Drawdown | -15.77% | -18.53% |

**Verdict:** V2 underperforms. It misses part of the bull run and does not protect drawdown in this regime.

## Key Learnings

1.  **Regime filters work for crashes, not for chop.** The strategy is excellent insurance for a 2020-style crash, but costly in a 2022-style sideways market.
2.  **Re-entry speed matters more than exit speed.** Switching entry from MA200 to MA50 improved return from 4.62% to 7.71%.
3.  **Whipsaw is the enemy.** 115 trades is too many. The next improvement is a confirmation filter (e.g., require price to stay above MA50 for 2 days before entering) to reduce false signals.
4.  **Sharpe < Buy & Hold means no free lunch.** The strategy reduces absolute risk, but does not improve risk-adjusted return over the full period. Reporting this honestly is essential.

## Project Structure
