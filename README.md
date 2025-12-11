# Supplier Performance & Procurement Analytics

This project evaluates supplier performance, risk, and segmentation:

- Generate synthetic purchase orders, quality inspections, and supplier master data
- Calculate KPIs (OTD, lead-time stats, defect rate, price deviation)
- Run Monte Carlo simulations to estimate late-delivery risk
- Build a composite Supplier Risk Index
- Cluster suppliers into strategic segments using K-means

## Quickstart

```bash
pip install -r requirements.txt
python data/generate_sample_data.py
python src/kpi_calculator.py
python src/risk_model.py
python src/clustering.py
```

Outputs are written into the `data/` folder.
# Supplier-Performance-Risk-Analytics
