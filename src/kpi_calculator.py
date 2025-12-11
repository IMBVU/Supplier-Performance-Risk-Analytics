import pandas as pd


def load_data(po_path, quality_path, supplier_path):
    po = pd.read_csv(po_path, parse_dates=["po_date", "delivery_date", "promised_date"])
    quality = pd.read_csv(quality_path)
    suppliers = pd.read_csv(supplier_path)
    return po, quality, suppliers


def compute_kpis(po: pd.DataFrame, quality: pd.DataFrame) -> pd.DataFrame:
    po["on_time"] = po["delivery_date"] <= po["promised_date"]
    otd = (
        po.groupby("supplier_id")["on_time"]
        .mean()
        .reset_index()
        .rename(columns={"on_time": "otd_pct"})
    )

    po["lead_time_days"] = (po["delivery_date"] - po["po_date"]).dt.days
    lt_stats = po.groupby("supplier_id")["lead_time_days"].agg(
        avg_lead_time="mean",
        std_lead_time="std",
    ).reset_index()

    po["avg_price_global"] = po.groupby("item_id")["unit_price"].transform("mean")
    po["price_dev_pct"] = (po["unit_price"] - po["avg_price_global"]) / po["avg_price_global"] * 100
    price_dev = po.groupby("supplier_id")["price_dev_pct"].mean().reset_index()

    quality["defect_rate"] = quality["defects"] / quality["inspected_qty"]
    defect = quality.groupby("supplier_id")["defect_rate"].mean().reset_index()

    kpi = (
        otd.merge(lt_stats, on="supplier_id", how="left")
        .merge(price_dev, on="supplier_id", how="left")
        .merge(defect, on="supplier_id", how="left")
    )

    return kpi


if __name__ == "__main__":
    po, quality, suppliers = load_data(
        "data/purchase_orders.csv",
        "data/quality_inspections.csv",
        "data/suppliers_master.csv",
    )
    kpis = compute_kpis(po, quality)
    kpis.to_csv("data/supplier_kpis.csv", index=False)
    print("Wrote data/supplier_kpis.csv")
