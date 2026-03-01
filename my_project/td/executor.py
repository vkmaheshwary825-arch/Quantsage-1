# td/executor.py

from binance.client import Client
from config import SYMBOL, API_KEY, API_SECRET


class TradeExecutor:
    """
    Live/Testnet trade executor
    Uses final_signal from latest candle only
    """

    def __init__(self):
        self.client = Client(API_KEY, API_SECRET, testnet=True)
        self.in_position = False  # simple state tracking

    def execute(self, df_15m):
        """
        df_15m must contain:
        - final_signal
        """

        # Use ONLY latest candle (execution parity)
        last_row = df_15m.iloc[-1]
        signal = int(last_row["final_signal"])

        # ------------------------
        # ENTRY
        # ------------------------
        if signal == 1 and not self.in_position:
            try:
                self.client.create_test_order(
                    symbol=SYMBOL,
                    side="BUY",
                    type="MARKET",
                    quantity=0.001  # fixed minimal qty
                )
                self.in_position = True
                print("LIVE BUY order placed")

            except Exception as e:
                print(f"BUY failed: {e}")

        # ------------------------
        # EXIT
        # ------------------------
        elif signal == -1 and self.in_position:
            try:
                self.client.create_test_order(
                    symbol=SYMBOL,
                    side="SELL",
                    type="MARKET",
                    quantity=0.001
                )
                self.in_position = False
                print("LIVE SELL order placed")

            except Exception as e:
                print(f"SELL failed: {e}")

        else:
            print("No live action taken")

def run_live(df_15m):
    executor = TradeExecutor()
    executor.execute(df_15m)
    return df_15m
