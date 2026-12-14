import pandas as pd
from forecasting.naive import naive


def test_repeats_last_value():
    s = pd.Series([10, 12, 14])
    assert list(naive(s, 2)) == [14, 14]
