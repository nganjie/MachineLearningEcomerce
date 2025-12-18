import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.Cluster import KMeans
import matplotlib.pyplot as plt
import seaborn as sns

# --------------------------------------------------------------
# 1. Chargement du dataframe RFM
# --------------------------------------------------------------
# Le dataframe doit contenir les colonnes : Recency, Frequency, Monetary
# Exemple :
rfm = pd.read_csv("rfm_results.csv")
print("Données RFM chargées avec succès.")
print(rfm.head())

# --------------------------------------------------------------
# 2. Sélection des variables RFM pour le clustering
# --------------------------------------------------------------
rfm_data = rfm[['Recency', 'Frequency', 'Monetary']].copy()

# --------------------------------------------------------------
# 3. Normalisation des données (obligatoire avant K-Means)
# --------------------------------------------------------------
# En effet R, F et M n’ont pas la même échelle
# Exemple : Recency = 80 jours, Monetary = 2000$
# Sans normalisation, K-Means serait faussé.

scaler = StandardScaler()
rfm_scaled = scaler.fit_transform(rfm_data)

# --------------------------------------------------------------
# 4. Trouver le nombre optimal de clusters (méthode du coude)
# --------------------------------------------------------------
inertia = []

for k in range(1, 11):
    kmeans = KMeans(n_clusters=k, random_state=42)
    kmeans.fit(rfm_scaled)
    inertia.append(kmeans.inertia_)

# Visualisation de la courbe du coude
plt.figure(figsize=(8,5))
plt.plot(range(1, 11), inertia, marker='o')
plt.title("Méthode du coude pour choisir le nombre de clusters")
plt.xlabel("Nombre de clusters (k)")
plt.ylabel("Inertia")
plt.grid(True)
plt.show()

# --------------------------------------------------------------
# 5. Choix du nombre optimal de clusters
# --------------------------------------------------------------
# En général, après affichage du coude, on choisit k entre 3 et 6
# Exemple : k = 4
k = 4

# --------------------------------------------------------------
# 6. Exécuter K-Means avec le k choisi
# --------------------------------------------------------------
kmeans = KMeans(n_clusters=k, random_state=42)
rfm['Cluster'] = kmeans.fit_predict(rfm_scaled)

# --------------------------------------------------------------
# 7. Analyse des clusters
# --------------------------------------------------------------
cluster_summary = rfm.groupby('Cluster').agg({
    'Recency': 'mean',
    'Frequency': 'mean',
    'Monetary': 'mean',
    'Recency': 'count'
}).rename(columns={'Recency': 'Count'})

print("\nRésumé des clusters :")
print(cluster_summary)

# --------------------------------------------------------------
# 8. Visualisations (facultatives mais recommandées)
# --------------------------------------------------------------

# Heatmap
# Sélection uniquement des colonnes numériques
numeric_cols = ['Recency', 'Frequency', 'Monetary']

cluster_means = rfm.groupby('Cluster')[numeric_cols].mean()

sns.heatmap(cluster_means, annot=True, cmap="Blues")
plt.title("Heatmap des clusters RFM")
plt.show()
# Scatter plot R vs F
plt.figure(figsize=(8,6))
sns.scatterplot(data=rfm, x='Recency', y='Frequency', hue='Cluster', palette='tab10')
plt.title("Clusters RFM : Recency vs Frequency")
plt.show()

# Scatter plot F vs M
plt.figure(figsize=(8,6))
sns.scatterplot(data=rfm, x='Frequency', y='Monetary', hue='Cluster', palette='tab10')
plt.title("Clusters RFM : Frequency vs Monetary")
plt.show()

# Scatter plot R vs M
plt.figure(figsize=(8,6))
sns.scatterplot(data=rfm, x='Recency', y='Monetary', hue='Cluster', palette='tab10')
plt.title("Clusters RFM : Recency vs Monetary")
plt.show()

# --------------------------------------------------------------
# 9. Export du RFM segmenté
# --------------------------------------------------------------
rfm.to_csv("rfm_clusterise.csv", index=False)
print("Fichier rfm_clusterise.csv enregistré.")
