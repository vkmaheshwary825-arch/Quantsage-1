# src/strategy/multi_tf.py
print("strategy.multi_tf file loaded")

import pandas as pd
from st.base import BaseStrategy


class MultiTimeframeStrategy(BaseStrategy):
    """
    Multi-timeframe strategy:
    - 15m = entry signal
    - 1h  = trend confirmation
    """

    def __init__(self):
        super().__init__()

    def prepare_higher_tf(self, df_1h: pd.DataFrame) -> pd.DataFrame:
        """
        Adds indicators on higher timeframe (1h)
        """

        df_1h = df_1h.copy()

        # EMA trend on 1H
        df_1h["ema_fast"] = df_1h["close"].ewm(span=20, adjust=False).mean()
        df_1h["ema_slow"] = df_1h["close"].ewm(span=50, adjust=False).mean()

        # Trend direction
        df_1h["trend"] = 0
        df_1h.loc[df_1h["ema_fast"] > df_1h["ema_slow"], "trend"] = 1
        df_1h.loc[df_1h["ema_fast"] < df_1h["ema_slow"], "trend"] = -1

        return df_1h

    def align_timeframes(
        self,
        df_15m: pd.DataFrame,
        df_1h: pd.DataFrame
    ) -> pd.DataFrame:
        """
        Align 1H trend with 15M candles
        """

        df_15m = df_15m.copy()
        df_1h = df_1h.copy()

        # Set index for merge
        df_15m = df_15m.set_index("open_time")
        df_1h = df_1h.set_index("open_time")

        # Forward-fill 1H trend into 15M
        df_15m["htf_trend"] = df_1h["trend"].reindex(
            df_15m.index,
            method="ffill"
        )

        df_15m = df_15m.reset_index()

        return df_15m

    def generate_final_signal(self, df_15m: pd.DataFrame) -> pd.DataFrame:
        """
        Final signal:
        - Trade ONLY if 15m signal agrees with 1h trend
        """

        df = df_15m.copy()
        df["final_signal"] = 0

        df.loc[
            (df["signal"] == 1) & (df["htf_trend"] == 1),
            "final_signal"
        ] = 1

        df.loc[
            (df["signal"] == -1) & (df["htf_trend"] == -1),
            "final_signal"
        ] = -1

        return df
