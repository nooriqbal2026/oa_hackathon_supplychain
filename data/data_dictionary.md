# Data Dictionary — Supply Chain Agent Hackathon

Synthetic dataset. Safe to share, no client-identifiable data. All figures are randomly
generated for the purpose of the hackathon — do not use for real business decisions.

## suppliers.csv (20 rows)
| Column | Type | Description |
|---|---|---|
| supplier_id | string | Unique supplier key, e.g. `SUP-001` |
| supplier_name | string | Supplier name |
| region | string | Country/region of the supplier |
| on_time_delivery_pct | float | % of historical orders delivered on time |
| quality_defect_rate_pct | float | % of units received with a quality defect |
| avg_lead_time_days | int | Average lead time from PO to delivery |
| risk_tier | string | `Low` / `Medium` / `High` — overall supplier risk |
| contract_value_gbp | int | Annual contract value in GBP |

## products.csv (90 rows)
| Column | Type | Description |
|---|---|---|
| product_id | string | Unique product key, e.g. `PRD-0001` |
| product_name | string | Product name |
| category | string | One of Electronics, Packaging, Raw Materials, Fasteners, Textiles, Chemicals |
| unit_cost_gbp | float | Cost per unit in GBP |
| reorder_point | int | Inventory level that triggers a reorder |
| reorder_qty | int | Standard reorder quantity |
| primary_supplier_id | string | FK to suppliers.supplier_id |
| shelf_life_days | float | Shelf life in days (blank = non-perishable) |

## inventory.csv (138 rows — snapshot)
| Column | Type | Description |
|---|---|---|
| product_id | string | FK to products.product_id |
| warehouse_id | string | Warehouse code (WH-LON, WH-MAN, WH-ROT, WH-SHA, WH-CHI) |
| on_hand_qty | int | Units currently on hand |
| in_transit_qty | int | Units currently in transit to this warehouse |
| snapshot_date | date | Date of the snapshot (2026-07-20) |

## orders.csv (600 rows — purchase orders, last ~6 months)
| Column | Type | Description |
|---|---|---|
| order_id | string | Unique PO key, e.g. `PO-00001` |
| product_id | string | FK to products.product_id |
| supplier_id | string | FK to suppliers.supplier_id |
| order_date | date | Date PO was raised |
| promised_delivery_date | date | Date supplier promised delivery |
| actual_delivery_date | date | Actual delivery date (blank if not yet delivered) |
| status | string | Delivered / In Transit / Delayed / Ordered |
| order_qty | int | Units ordered |
| unit_cost_gbp | float | Cost per unit at time of order |
| total_value_gbp | float | order_qty × unit_cost_gbp |
| destination_warehouse | string | Receiving warehouse code |

## shipments.csv (574 rows)
| Column | Type | Description |
|---|---|---|
| shipment_id | string | Unique shipment key, e.g. `SHP-00001` |
| order_id | string | FK to orders.order_id |
| carrier | string | Freight carrier |
| mode | string | Sea / Air / Road / Rail |
| departure_date | date | Departure date |
| eta_date | date | Original ETA |
| actual_arrival_date | date | Actual arrival (blank if not yet arrived) |
| status | string | Delivered / In Transit / Delayed |
| co2_kg_estimate | float | Estimated CO2 in kg for the leg |

## demand_forecast.csv (480 rows — 40 products × 12 weeks)
| Column | Type | Description |
|---|---|---|
| product_id | string | FK to products.product_id |
| week_start | date | Start of forecast week |
| forecast_units | int | Forecast demand in units |
| forecast_method | string | Method used to generate the forecast |

## Suggested joins
- `orders.product_id → products.product_id`
- `orders.supplier_id → suppliers.supplier_id`
- `shipments.order_id → orders.order_id`
- `inventory.product_id → products.product_id`
- `demand_forecast.product_id → products.product_id`
