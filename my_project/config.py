# config/config.py

from binance.client import Client

# -----------------------------
# Project Info
# -----------------------------
PROJECT_NAME = "IN_YOUR_HAND"
TRADING_ENV = "BINANCE_TESTNET"

# -----------------------------
# Binance API (Testnet)
# -----------------------------
API_KEY = ""
API_SECRET = ""

client = Client(API_KEY, API_SECRET, testnet=True)

# -----------------------------
# Trading Settings
# -----------------------------
SYMBOL = "BTCUSDT"

ENTRY_TF = "15m"
CONFIRM_TF = "1h"

ACCOUNT_EQUITY = 10000000.0
RISK_PER_TRADE = 0.01

ATR_PERIOD = 14
ATR_MULTIPLIER_SL = 1.5
ATR_MULTIPLIER_TP = 3.0
