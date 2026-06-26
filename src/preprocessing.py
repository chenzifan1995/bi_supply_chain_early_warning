
import pandas as pd

def preprocess(df):
    X = df.drop(columns=["label"])
    y = df["label"]
    return X, y
