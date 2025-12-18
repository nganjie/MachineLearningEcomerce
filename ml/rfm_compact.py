# -*- coding: utf-8 -*-
"""
Classe pour l'analyse RFM Olist
"""

import pandas as pd
import numpy as np
from datetime import datetime

class RFMModel:
    def __init__(self, orders_path, customers_path, order_items_path):
        """
        Initialisation avec les fichiers CSV
        """
        self.orders_path = orders_path
        self.customers_path = customers_path
        self.order_items_path = order_items_path
        
        self.orders = None
        self.customers = None
        self.order_items = None
        self.rfm = None

    # -----------------------------
    # Chargement des données
    # -----------------------------
    def load_data(self):
        self.orders = pd.read_csv(self.orders_path)
        self.customers = pd.read_csv(self.customers_path)
        self.order_items = pd.read_csv(self.order_items_path)
        
        # Filtrer les commandes livrées
        self.orders = self.orders[self.orders['order_status'] == 'delivered']
        self.orders['order_purchase_timestamp'] = pd.to_datetime(self.orders['order_purchase_timestamp'])

    # -----------------------------
    # Calcul RFM
    # -----------------------------
    def compute_rfm(self):
        # Fusion orders + order_items
        df = pd.merge(self.orders, self.order_items, on='order_id', how='inner')
        
        # Montant total par item (prix * quantité ou correction freight)
        df['total_price'] = df['price'] - df['freight_value']  # simple approximation
        
        # Calcul RFM par client
        rfm = df.groupby('customer_id').agg({
            'order_purchase_timestamp': lambda x: (datetime.now() - x.max()).days,
            'order_id': 'nunique',
            'total_price': 'sum'
        }).reset_index()

        rfm.rename(columns={
            'order_purchase_timestamp': 'Recency',
            'order_id': 'Frequency',
            'total_price': 'Monetary'
        }, inplace=True)

        # Attribution des scores
        print(rfm['Frequency'].value_counts())
        print(rfm['Frequency'].nunique())
        rfm['R_score'] = pd.qcut(rfm['Recency'], 5, labels=[5,4,3,2,1])
        bins = [0, 1, 2, 5, 10, rfm['Frequency'].max()]
        labels = [1,2,3,4,5]
        rfm['F_score'] = pd.cut(rfm['Frequency'], bins=bins, labels=labels, include_lowest=True)
        rfm['M_score'] = pd.qcut(rfm['Monetary'], 5, labels=[1,2,3,4,5])

        rfm['RFM_Score'] = rfm['R_score'].astype(str) + rfm['F_score'].astype(str) + rfm['M_score'].astype(str)

        self.rfm = rfm
        return rfm

    # -----------------------------
    # Segmentation simple
    # -----------------------------
    def segment_clients(self):
        if self.rfm is None:
            raise ValueError("RFM non calculé. Exécuter compute_rfm() d'abord.")

        def segment_rfm(df):
            if df['R_score'] >= 4 and df['F_score'] >= 4:
                return 'Champions'
            elif df['R_score'] >= 3 and df['F_score'] >= 3:
                return 'Fidèles'
            elif df['R_score'] <= 2 and df['F_score'] >= 4:
                return 'Risque de churn'
            else:
                return 'Autres'

        self.rfm['Segment'] = self.rfm.apply(segment_rfm, axis=1)
        return self.rfm

    # -----------------------------
    # Exporter le résultat RFM
    # -----------------------------
    def export_rfm(self, filename='rfm_olist.csv'):
        if self.rfm is not None:
            self.rfm.to_csv(filename, index=False)
            print(f"RFM exporté vers {filename}")
        else:
            print("RFM non calculé, rien à exporter.")


# -----------------------------
# Exemple d'utilisation
# -----------------------------
if __name__ == "__main__":
    model = RFMModel(
        orders_path='E:\\projet pro\\machinlearningEcommerce\\archive\\olist_orders_dataset.csv',
        customers_path='E:\\projet pro\\machinlearningEcommerce\\archive\\olist_customers_dataset.csv',
        order_items_path='E:\\projet pro\\machinlearningEcommerce\\archive\\olist_order_items_dataset.csv'
    )

    model.load_data()
    rfm = model.compute_rfm()
    rfm_segmented = model.segment_clients()
    model.export_rfm()

    print(rfm_segmented.head(10))
