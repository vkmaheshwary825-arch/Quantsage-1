print("RUN.PY STARTED")

# -------------------------
# Core libraries
# -------------------------
import pandas as pd
import numpy as np
import datetime as dt

# -------------------------
# Technical indicators
# -------------------------
import ta

# -------------------------
# Core imports
# -------------------------
from config import SYMBOL, ENTRY_TF
from data import get_15m_data, get_1h_data

from st.base import BaseStrategy
from st.multi_tf import MultiTimeframeStrategy

from bt.backtest import run_backtest
from td.executor import TradeExecutor  # <- use class directly


# ------------------------
# Load data
# ------------------------
df_15m = get_15m_data()
df_1h = get_1h_data()
print("Data loaded")


# ------------------------
# Strategy pipeline
# ------------------------
strategy = MultiTimeframeStrategy()

# Add indicators
df_15m = strategy.add_indicators(df_15m)
df_15m = strategy.generate_signal(df_15m)

df_1h = strategy.prepare_higher_tf(df_1h)
df_15m = strategy.align_timeframes(df_15m, df_1h)

df_15m = strategy.generate_final_signal(df_15m)
print("Signals generated")


# ------------------------
# BACKTEST
# ------------------------

# Rename columns for Backtesting.py
df_bt = df_15m.rename(columns={
    "open": "Open",
    "high": "High",
    "low": "Low",
    "close": "Close",
    "volume": "Volume"
})

backtest_stats = run_backtest(df_bt)
backtest_stats.to_csv("dt/backtest.csv", index=False)
print("Backtest CSV generated")



# ------------------------
# LIVE (SIMULATED on Testnet)
# ------------------------
executor = TradeExecutor()
# for live, create dummy position_size column (or calculate based on risk)
df_15m["position_size"] = 0.01  # 0.01 BTC per trade for example
executor.execute(df_15m)
# also save to CSV
df_15m.to_csv("dt/live.csv", index=False)
print("Live trading CSV generated")

print("RUN COMPLETED SUCCESSFULLY")
