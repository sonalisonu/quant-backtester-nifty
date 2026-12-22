import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from strategy import add_signals_v1, add_signals_v2

# Load data (run data.py first to generate data/nifty.csv)
df = pd.read_csv("data/nifty.csv", index_col=0, parse_dates=True)
df = add_signals_v1(df)
df = add_signals_v2(df)

COST = 0.0005
SLIPPAGE = 0.0005

df['daily_ret'] = df['close'].pct_change()

# V1 Backtest
df['strategy_ret'] = df['position'] * df['daily_ret']
df['trades'] = df['position'].diff().abs().fillna(0)
df['net_ret'] = df['strategy_ret'] - df['trades'] * (COST + SLIPPAGE)
df['strategy_equity'] = (1 + df['net_ret']).cumprod() * 100

# V2 Backtest
df['strategy_ret_v2'] = df['position_v2'] * df['daily_ret']
df['trades_v2'] = df['position_v2'].diff().abs().fillna(0)
df['net_ret_v2'] = df['strategy_ret_v2'] - df['trades_v2'] * (COST + SLIPPAGE)
df['equity_v2'] = (1 + df['net_ret_v2']).cumprod() * 100
df['buy_hold_equity'] = (1 + df['daily_ret']).cumprod() * 100

def metrics(returns, name="Strategy"):
    ann_ret = returns.mean() * 252
    ann_vol = returns.std() * np.sqrt(252)
    sharpe = ann_ret / ann_vol if ann_vol != 0 else 0
    equity = (1 + returns).cumprod()
    peak = equity.cummax()
    dd = (equity - peak) / peak
    print(f"--- {name} ---")
    print(f"Annual Return: {ann_ret*100:.2f}% | Sharpe: {sharpe:.2f} | Max DD: {dd.min()*100:.2f}%")

metrics(df['daily_ret'], "Buy & Hold")
metrics(df['net_ret'], "V1")
metrics(df['net_ret_v2'], "V2")
print(f"V2 Total Trades: {int(df['trades_v2'].sum())}")

plt.figure(figsize=(14,6))
plt.plot(df['buy_hold_equity'], label='Buy & Hold', alpha=0.6)
plt.plot(df['strategy_equity'], label='V1', alpha=0.8)
plt.plot(df['equity_v2'], label='V2', linewidth=2)
plt.legend()
plt.title("Nifty: V1 vs V2 vs Buy & Hold")
plt.show()
