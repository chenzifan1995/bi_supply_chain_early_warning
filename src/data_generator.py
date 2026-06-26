
import numpy as np
import pandas as pd

def generate_data(n=2000, seed=42):
    np.random.seed(seed)
    supplier_reliability = np.random.beta(8, 2, n)
    demand_spike = np.random.normal(0, 1, n)
    lead_time = np.random.normal(10, 2, n) - 2 * supplier_reliability + 1.5 * abs(demand_spike)

    macro_shock = np.random.binomial(1, 0.1, n)

    disruption = (
        (lead_time > 12).astype(int)
        + (supplier_reliability < 0.4).astype(int)
        + macro_shock
    )
    disruption = (disruption > 0).astype(int)

    return pd.DataFrame({
        "supplier_reliability": supplier_reliability,
        "demand_spike": demand_spike,
        "lead_time": lead_time,
        "macro_shock": macro_shock,
        "label": disruption
    })
