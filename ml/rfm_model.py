import pandas as pd
import numpy as np

class RFMModel:

    def __init__(self, orders_path, order_items_path):
        """
        Initialisation avec les fichiers CSV
        """
        self.orders_path = orders_path
        self.order_items_path = order_items_path
        
        self.orders = None
        self.order_items = None
        self.rfm = None

    # -----------------------------
    # Chargement des données
    # -----------------------------
    def load_data(self):
        self.orders = pd.read_csv(self.orders_path)
        self.order_items = pd.read_csv(self.order_items_path)

    # -----------------------------
    # Calcul RFM
    # -----------------------------
    def prepare_data(self):
        """ Fusionne les tables pour calculer le montant total par commande """
        data = self.orders.merge(
            self.order_items,
            on='order_id',
            how='left'
        )

        data['price'] = data['price'].astype(float)
        data['order_purchase_timestamp'] = pd.to_datetime(data['order_purchase_timestamp'])

        return data

    def compute_rfm(self):
        data = self.prepare_data()

        # Date de référence = dernière date du dataset
        reference_date = data['order_purchase_timestamp'].max()

        rfm = data.groupby('customer_id').agg({
            'order_purchase_timestamp': lambda x: (reference_date - x.max()).days,
            'order_id': 'count',
            'price': 'sum'
        })

        rfm.columns = ['Recency', 'Frequency', 'Monetary']
        

        # Score R,F,M en quantiles (1 à 5)
        print(rfm['Frequency'].value_counts())
        print(rfm['Frequency'].nunique())
        rfm['R_score'] = pd.qcut(rfm['Recency'], 5, labels=[5,4,3,2,1], duplicates='drop')
        bins = [0, 1, 2, 5, 10, rfm['Frequency'].max()]
        labels = [1,2,3,4,5]
        rfm['F_score'] = pd.cut(rfm['Frequency'], bins=bins, labels=labels, include_lowest=True)

        rfm['M_score'] = pd.qcut(rfm['Monetary'], 5, labels=[1,2,3,4,5], duplicates='drop')


        # Score final
        rfm['RFM_score'] = rfm['R_score'].astype(str) + rfm['F_score'].astype(str) + rfm['M_score'].astype(str)

        self.rfm = rfm
        return rfm

    def segment_customers(self):
        """ Création de segments à partir du score RFM """
        if self.rfm is None:
            self.compute_rfm()

        def Segment(score):
            r, f, m = int(score[0]), int(score[1]), int(score[2])

            if r >=4 and f >=4 and m >=4:
                return "VIP"
            elif r >=4 and f >=3:
                return "Fidèle"
            elif r >=3 and f >=2:
                return "Potentiel"
            elif r <=2 and f <=2:
                return "À risque"
            elif r == 1:
                return "Perdu"
            else:
                return "Standard"

        self.rfm['Segment'] = self.rfm['RFM_score'].apply(Segment)

        return self.rfm

    def export_to_csv(self, path="rfm_results.csv"):
        if self.rfm is not None:
            self.rfm.to_csv(path)
            return True
        return False


if __name__ == "__main__":
    model = RFMModel(
        orders_path='E:\\projet pro\\machinlearningEcommerce\\archive\\olist_orders_dataset.csv',
        order_items_path='E:\\projet pro\\machinlearningEcommerce\\archive\\olist_order_items_dataset.csv'
    )

    model.load_data()
    rfm = model.compute_rfm()
    rfm_segmented = model.segment_customers()
    model.export_to_csv()

    print(rfm_segmented.head(10))


