import pandas as pd
import joblib
# Charger le modèle et scaler
scaler = joblib.load('scaler_rfm.pkl')
rf_model = joblib.load('rfm_predictive_model.pkl')

# Exemple : nouveau client
nouveau_client = pd.DataFrame({'Recency':[10], 'Frequency':[5], 'Monetary':[300]})
nouveau_client_scaled = scaler.transform(nouveau_client)

# Prédire le Cluster
cluster_pred = rf_model.predict(nouveau_client_scaled)
print("Le Cluster prédictif pour le client est :", cluster_pred[0])
