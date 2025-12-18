import pandas as pd
from rfm_model import RFMModel

# Charger les fichiers Excel
# Doublez chaque \
orders = pd.read_csv("E:\\projet pro\\machinlearningEcommerce\\archive\\olist_orders_dataset.csv")
order_items = pd.read_csv("E:\\projet pro\\machinlearningEcommerce\\archive\\olist_order_items_dataset.csv")
print("Fichiers chargés avec succès.")
model = RFMModel(orders, order_items)

rfm = model.compute_rfm()
segments = model.segment_customers()

print(segments.head())

# Export en CSV si besoin
model.export_to_csv("rfm_results.csv")

