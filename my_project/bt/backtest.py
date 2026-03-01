# src/bt/backtest.py

import pandas as pd
from backtesting import Strategy
from backtesting.lib import FractionalBacktest  # <- fractional trading for crypto


class SignalStrategy(Strategy):
    """
    Backtesting.py compatible wrapper
    Uses final_signal generated earlier
    """

    def init(self):
        pass

    def next(self):
        signal = self.data.final_signal[-1]

        if signal == 1 and not self.position:
            self.buy()
        elif signal == -1 and self.position:
            self.position.close()


def run_backtest(df_15m: pd.DataFrame):
    """
    df_15m MUST already contain:
    - open, high, low, close, volume
    - final_signal
    """

    df_15m = df_15m.copy()
    df_15m["open_time"] = pd.to_datetime(df_15m["open_time"])
    df_15m = df_15m.set_index("open_time")

    bt = FractionalBacktest(
        df_15m,
        SignalStrategy,
        cash=10_000,      # starting capital
        commission=0.0,
        exclusive_orders=True
    )

    stats = bt.run()
    return stats
