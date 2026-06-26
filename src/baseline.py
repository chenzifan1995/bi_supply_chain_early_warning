
import pandas as pd

def rule_based_score(df):
    pred = (
        (df["lead_time"] > 12).astype(int)
        + (df["supplier_reliability"] < 0.5).astype(int)
        + df["macro_shock"]
    )
    return (pred > 0).astype(int)
