# src/strategy/base.py
print("strategy.base file loaded")

import pandas as pd
import ta


class BaseStrategy:
    """
    Base strategy:
    - Works ONLY on single timeframe (15m)
    - Adds indicators
    - Generates raw buy/sell signal
    """

    def __init__(self):
        # Indicator parameters (same as terminal)
        self.ema_fast_period = 20
        self.ema_slow_period = 50
        self.rsi_period = 14

    def add_indicators(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Adds technical indicators to dataframe
        """

        df = df.copy()

        # EMA
        df["ema_fast"] = ta.trend.EMAIndicator(
            close=df["close"],
            window=self.ema_fast_period
        ).ema_indicator()

        df["ema_slow"] = ta.trend.EMAIndicator(
            close=df["close"],
            window=self.ema_slow_period
        ).ema_indicator()

        # RSI
        df["rsi"] = ta.momentum.RSIIndicator(
            close=df["close"],
            window=self.rsi_period
        ).rsi()

        # MACD
        macd = ta.trend.MACD(close=df["close"])
        df["macd"] = macd.macd()
        df["macd_signal"] = macd.macd_signal()

        return df

    def generate_signal(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Generates raw trading signal:
        1  = BUY
        -1 = SELL
        0  = NO SIGNAL
        """

        df = df.copy()

        df["signal"] = 0

        # EMA crossover logic (same as terminal)
        df.loc[df["ema_fast"] > df["ema_slow"], "signal"] = 1
        df.loc[df["ema_fast"] < df["ema_slow"], "signal"] = -1

        return df
