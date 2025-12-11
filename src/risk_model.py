import numpy as np
import pandas as pd


def monte_carlo_lead_time_risk(
    kpis: pd.DataFrame,
    n_simulations: int = 5000,
    service_target_days: int = 10,
) -> pd.DataFrame:
    results = []

    for _, row in kpis.iterrows():
        supplier_id = row["supplier_id"]
        mu = row["avg_lead_time"]
        sigma = row["std_lead_time"]

        if pd.isna(mu) or pd.isna(sigma) or sigma == 0:
            delay_prob = np.nan
        else:
            simulated_lt = np.random.normal(loc=mu, scale=sigma, size=n_simulations)
            delay_prob = (simulated_lt > service_target_days).mean()

        results.append({"supplier_id": supplier_id, "delay_prob": delay_prob})

    return pd.DataFrame(results)


def build_supplier_risk_index(
    kpis: pd.DataFrame,
    mc_risk: pd.DataFrame,
    w_otd=0.4,
    w_defect=0.3,
    w_delay=0.3,
) -> pd.DataFrame:
    df = kpis.merge(mc_risk, on="supplier_id", how="left")

    for col in ["otd_pct", "defect_rate", "delay_prob"]:
        if col not in df.columns:
            continue
        df[f"{col}_norm"] = (df[col] - df[col].min()) / (df[col].max() - df[col].min() + 1e-9)

    df["risk_index"] = (
        w_otd * (1 - df["otd_pct_norm"])
        + w_defect * df["defect_rate_norm"]
        + w_delay * df["delay_prob_norm"]
    )

    return df


if __name__ == "__main__":
    kpis = pd.read_csv("data/supplier_kpis.csv")
    mc = monte_carlo_lead_time_risk(kpis, n_simulations=5000, service_target_days=10)
    risk = build_supplier_risk_index(kpis, mc)
    risk.to_csv("data/supplier_risk_index.csv", index=False)
    print("Wrote data/supplier_risk_index.csv")
