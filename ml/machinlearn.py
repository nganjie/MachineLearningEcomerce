import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix
import joblib

# Charger le fichier RFM clusterisé
rfm = pd.read_csv('rfm_clusterise.csv')

# Features : Recency, Frequency, Monetary
X = rfm[['Recency', 'Frequency', 'Monetary']]

# Labels : Cluster
y = rfm['Cluster']

# Séparer en train/test
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Créer le modèle
rf_model = RandomForestClassifier(n_estimators=200, random_state=42)
rf_model.fit(X_train_scaled, y_train)

# Prédiction
y_pred = rf_model.predict(X_test_scaled)

# Évaluation
print(classification_report(y_test, y_pred))
print(confusion_matrix(y_test, y_pred))
# Sauvegarder le scaler et le modèle
joblib.dump(scaler, 'scaler_rfm.pkl')
joblib.dump(rf_model, 'rfm_predictive_model.pkl')


