import pandas as pd


def naive(s: pd.Series, h: int) -> pd.Series:
    """Repeat the last value."""
    return pd.Series([s.iloc[-1]] * h)
