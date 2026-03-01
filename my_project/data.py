print("data.py loaded")

import pandas as pd
from binance.client import Client
from config import SYMBOL, ENTRY_TF, CONFIRM_TF, API_KEY, API_SECRET


client = Client(API_KEY, API_SECRET, testnet=True)


def get_15m_data(limit=500):
    klines = client.get_klines(
        symbol=SYMBOL,
        interval=ENTRY_TF,
        limit=limit
    )

    df = pd.DataFrame(klines, columns=[
        "open_time","open","high","low","close","volume",
        "close_time","qav","trades",
        "tb_base","tb_quote","ignore"
    ])

    df = df[["open_time","open","high","low","close","volume"]]
    df["open_time"] = pd.to_datetime(df["open_time"], unit="ms")

    for c in ["open","high","low","close","volume"]:
        df[c] = df[c].astype(float)

    df = df.sort_values("open_time").reset_index(drop=True)
    return df


def get_1h_data(limit=300):
    klines = client.get_klines(
        symbol=SYMBOL,
        interval=CONFIRM_TF,
        limit=limit
    )

    df = pd.DataFrame(klines, columns=[
        "open_time","open","high","low","close","volume",
        "close_time","qav","trades",
        "tb_base","tb_quote","ignore"
    ])

    df = df[["open_time","open","high","low","close","volume"]]
    df["open_time"] = pd.to_datetime(df["open_time"], unit="ms")

    for c in ["open","high","low","close","volume"]:
        df[c] = df[c].astype(float)

    df = df.sort_values("open_time").reset_index(drop=True)
    return df
