import os
import numpy as np
import pandas as pd

np.random.seed(42)


def generate_suppliers(n_suppliers=8):
    supplier_ids = [f"S{i+1}" for i in range(n_suppliers)]
    names = [f"Supplier_{i+1}" for i in range(n_suppliers)]
    return pd.DataFrame({"supplier_id": supplier_ids, "supplier_name": names})


def generate_purchase_orders(suppliers_df, n_po=1000):
    supplier_ids = suppliers_df["supplier_id"].tolist()
    items = ["ITEM_A", "ITEM_B", "ITEM_C"]
    rows = []

    dates = pd.date_range("2024-01-01", "2024-06-30", freq="D").tolist()

    for _ in range(n_po):
        sup = np.random.choice(supplier_ids)
        item = np.random.choice(items)
        po_date = np.random.choice(dates)
        promised_days = np.random.randint(5, 15)
        delivery_variation = np.random.normal(loc=0, scale=3)
        delivery_days = max(1, int(promised_days + delivery_variation))

        promised_date = po_date + pd.Timedelta(days=promised_days)
        delivery_date = po_date + pd.Timedelta(days=delivery_days)

        qty = np.random.randint(10, 200)
        base_price = {"ITEM_A": 10, "ITEM_B": 20, "ITEM_C": 30}[item]
        price_noise = np.random.normal(loc=0, scale=1.5)
        unit_price = max(1, base_price + price_noise)

        rows.append({
            "po_id": len(rows) + 1,
            "supplier_id": sup,
            "item_id": item,
            "po_date": po_date,
            "promised_date": promised_date,
            "delivery_date": delivery_date,
            "qty_ordered": qty,
            "qty_received": qty,
            "unit_price": round(unit_price, 2),
        })

    return pd.DataFrame(rows)


def generate_quality_inspections(suppliers_df, n_inspections_per_supplier=20):
    rows = []
    for sup in suppliers_df["supplier_id"]:
        for _ in range(n_inspections_per_supplier):
            inspected = np.random.randint(50, 500)
            base_defect_rate = np.random.uniform(0.01, 0.05)
            defects = np.random.binomial(inspected, base_defect_rate)
            rows.append({
                "supplier_id": sup,
                "inspected_qty": inspected,
                "defects": defects,
            })
    return pd.DataFrame(rows)


if __name__ == "__main__":
    os.makedirs("data", exist_ok=True)

    suppliers = generate_suppliers()
    po = generate_purchase_orders(suppliers)
    quality = generate_quality_inspections(suppliers)

    suppliers.to_csv("data/suppliers_master.csv", index=False)
    po.to_csv("data/purchase_orders.csv", index=False)
    quality.to_csv("data/quality_inspections.csv", index=False)

    print("Generated suppliers_master.csv, purchase_orders.csv, quality_inspections.csv")
