import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans


def cluster_suppliers(risk_df: pd.DataFrame, n_clusters: int = 4) -> pd.DataFrame:
    features = ["otd_pct", "defect_rate", "avg_lead_time", "price_dev_pct", "risk_index"]
    X = risk_df[features].fillna(risk_df[features].mean())

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
    labels = kmeans.fit_predict(X_scaled)

    risk_df["cluster"] = labels
    mapping = {0: "Strategic", 1: "Leverage", 2: "Bottleneck", 3: "Routine"}
    risk_df["segment"] = risk_df["cluster"].map(mapping).fillna("Other")
    return risk_df


if __name__ == "__main__":
    risk = pd.read_csv("data/supplier_risk_index.csv")
    clustered = cluster_suppliers(risk, n_clusters=4)
    clustered.to_csv("data/supplier_segments.csv", index=False)
    print("Wrote data/supplier_segments.csv")
