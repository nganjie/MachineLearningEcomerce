from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.ensemble import RandomForestClassifier
import joblib
import os

app = FastAPI(title="RFM Customer Analytics API")
#venv\Scripts\activate
#uvicorn main:app --reload
CSV_FILE = "../rfm_clusterise.csv"
SCALER_FILE = "../scaler_rfm.pkl"
MODEL_FILE = "../rfm_predictive_model.pkl"
CUSTOMERS_FILE = "../archive/olist_customers_dataset.csv"
ORDER_FILE = "../archive/olist_orders_dataset.csv"
ORDER_ITEMS_FILE = "../archive/olist_order_items_dataset.csv"
PAYMENTS_FILE = "../archive/olist_order_payments_dataset.csv"
PRODUCTS_FILE = "../archive/olist_products_dataset.csv"
CATEGORY_FILE = "../archive/product_category_name_translation.csv"
customers = pd.read_csv(CUSTOMERS_FILE)
orders = pd.read_csv(ORDER_FILE)
order_items = pd.read_csv(ORDER_ITEMS_FILE)
payments = pd.read_csv(PAYMENTS_FILE)
products = pd.read_csv(PRODUCTS_FILE)
cat_translation = pd.read_csv(CATEGORY_FILE)
customers_df = pd.read_csv(CUSTOMERS_FILE)
customers_df.columns = customers_df.columns.str.strip()



# ----------- Initialisation des données -----------

rfm_df = pd.read_csv(CSV_FILE)
print(rfm_df.head())
#rfm_df.columns = rfm_df.columns.str.strip().str.lower()  # nettoyage 
# Fusion sur customer_id
merged_df = rfm_df.merge(customers_df, on="customer_id", how="left")


# Vérifier colonnes critiques
required_cols = ['customer_id','Recency','Frequency','Monetary','R_score','F_score','M_score','RFM_score','Segment','Cluster']

for col in required_cols:
    if col not in rfm_df.columns:
        raise ValueError(f"Colonne manquante dans CSV: {col}")

# Conversion numérique
rfm_df[['Recency','Frequency','Monetary','R_score','F_score','M_score','RFM_score']] = \
    rfm_df[['Recency','Frequency','Monetary','R_score','F_score','M_score','RFM_score']].apply(pd.to_numeric, errors='coerce')

# Création du scaler
if not os.path.exists(SCALER_FILE):
    scaler = StandardScaler()
    scaler.fit(rfm_df[['Recency','Frequency','Monetary']])
    joblib.dump(scaler, SCALER_FILE)
else:
    scaler = joblib.load(SCALER_FILE)

# Création du modèle prédictif (RandomForest)
if not os.path.exists(MODEL_FILE):
    model = RandomForestClassifier(n_estimators=200, random_state=42)
    model.fit(rfm_df[['Recency','Frequency','Monetary']], rfm_df['Cluster'])
    joblib.dump(model, MODEL_FILE)
else:
    model = joblib.load(MODEL_FILE)


def compute_dashboard_metrics():

    # ---- 1️⃣ Total Clients ----
    total_clients = customers["customer_unique_id"].nunique()

    # ---- 2️⃣ Total Revenus ----
    total_revenue = payments["payment_value"].sum()

    # ---- 3️⃣ Total Commandes ----
    total_orders = orders["order_id"].nunique()

    # ---- 4️⃣ Taux de rétention ----
    orders_per_customer = orders.groupby("customer_id").size()
    retained_customers = (orders_per_customer > 1).sum()
    retention_rate = round((retained_customers / total_clients) * 100, 2)

    # ---- 5️⃣ Évolution mensuelle des ventes ----
    orders["order_purchase_timestamp"] = pd.to_datetime(orders["order_purchase_timestamp"])
    monthly_sales = (
        orders.groupby(orders["order_purchase_timestamp"].dt.to_period("M"))
        .size()
        .reset_index(name="total")
    )
    monthly_sales["month"] = monthly_sales["order_purchase_timestamp"].astype(str)

    # ---- 6️⃣ Répartition des catégories produits ----
    items_with_products = pd.merge(order_items, products, on="product_id", how="left")
    items_with_products = pd.merge(
        items_with_products,
        cat_translation,
        on="product_category_name",
        how="left"
    )

    categories_sales = (
        items_with_products.groupby("product_category_name_english").size().sort_values(ascending=False)
    )

    categories_sales = categories_sales.reset_index()
    categories_sales.columns = ["category", "total"]

    # ---- RÉSULTATS -------
    return {
        "total_clients": int(total_clients),
        "total_revenue": float(total_revenue),
        "total_orders": int(total_orders),
        "retention_rate": retention_rate,
        "sales_evolution": monthly_sales.to_dict(orient="records"),
        "product_categories": categories_sales.to_dict(orient="records"),
        "rfm_summary": kpi_dashboardDef()
    }




origins = [
    "*"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
def kpi_dashboardDef():
    # KPIs globaux
    total_clients = len(rfm_df)
    total_monetary = rfm_df['Monetary'].sum()
    avg_order_value = rfm_df['Monetary'].mean()

    # KPIs par Cluster
    cluster_summary_df = rfm_df.groupby('Cluster').agg({
        'Recency':'mean',
        'Frequency':'mean',
        'Monetary':['mean','count']
    }).round(1)

    # Aplatir multi-index
    cluster_summary_df.columns = ['_'.join(col).strip() for col in cluster_summary_df.columns.values]
    clusters_summary = cluster_summary_df.reset_index().to_dict(orient='records')

    # KPIs par Segment
    segment_summary_df = rfm_df.groupby('Segment').agg({
        'Monetary':'sum',
        'customer_id':'count'
    }).reset_index().rename(columns={'customer_id':'num_clients'})
    segments_summary = segment_summary_df.to_dict(orient='records')

    return {
        "total_clients": total_clients,
        "total_monetary": total_monetary,
        "avg_order_value": round(avg_order_value,2),
        "clusters_summary": clusters_summary,
        "segments_summary": segments_summary
    }

# ----------- Endpoints -----------

@app.get("/")
def root():
    return {"message": "API RFM Customer Analytics opérationnelle"}

# ----- KPI Dashboard -----
@app.get("/dashboard_stats")
def dashboard_stats():
    return compute_dashboard_metrics()
@app.get("/kpi_dashboard")
def kpi_dashboard():
    # KPIs globaux
    return kpi_dashboardDef()

# ----- Analyse RFM détaillée pour tous les clients -----
@app.get("/rfm_clients")
def rfm_clients(page: int = Query(1, ge=1), per_page: int = Query(50, ge=1, le=500)):
    """
    Retourne les clients avec pagination.
    - page: numéro de page (1 par défaut)
    - per_page: nombre de clients par page (50 par défaut, max 500)
    """
    start = (page - 1) * per_page
    end = start + per_page
    total = len(merged_df)
    data = merged_df.iloc[start:end].to_dict(orient="records")

    return {
        "page": page,
        "per_page": per_page,
        "total_clients": total,
        "total_pages": (total + per_page - 1) // per_page,
        "body": data
    }

# ----- Prédiction Cluster pour un client -----
@app.get("/predict/{customer_id}")
def predict_customer(customer_id: str):
    client = rfm_df[rfm_df['customer_id']==customer_id]
    if client.empty:
        raise HTTPException(status_code=404, detail="Client non trouvé")
    
    X = client[['Recency','Frequency','Monetary']]
    #return X.to_dict(orient='records')[0]
    X_scaled = scaler.transform(X)
    predicted_cluster = model.predict(X_scaled)[0]

    return {
        "customer_id": customer_id,
        "Recency": int(client['Recency'].values[0]),
        "Frequency": int(client['Frequency'].values[0]),
        "Monetary": float(client['Monetary'].values[0]),
        "predicted_cluster": int(predicted_cluster)
    }

# ----- Prédiction batch -----
@app.get("/predict_batch")
def predict_batch():
    X = rfm_df[['Recency','Frequency','Monetary']]
    X_scaled = scaler.transform(X)
    rfm_df['predicted_cluster'] = model.predict(X_scaled)
    return rfm_df[['customer_id','Recency','Frequency','Monetary','predicted_cluster']].to_dict(orient='records')
@app.get("/customers")
def get_customers(
    page: int = Query(1, ge=1),
    per_page: int = Query(50, ge=1, le=500),
    search: str = Query(None, description="Texte à rechercher dans customer_id ou email")
):
    """
    Retourne la liste des clients avec pagination et recherche optionnelle.
    """
    df_filtered = customers_df.copy()

    # Filtre si recherche définie
    if search:
        df_filtered = df_filtered[df_filtered.apply(
            lambda row: search.lower() in str(row['customer_id']).lower() or
                        search.lower() in str(row['customer_unique_id']).lower() or
                        search.lower() in str(row['customer_zip_code_prefix']).lower() or
                        search.lower() in str(row['customer_city']).lower() or
                        search.lower() in str(row['customer_state']).lower(),
            axis=1
        )]

    total = len(df_filtered)
    start = (page - 1) * per_page
    end = start + per_page
    df_page = df_filtered.iloc[start:end]

    return {
        "page": page,
        "per_page": per_page,
        "total_clients": total,
        "total_pages": (total + per_page - 1) // per_page,
        "body": df_page.to_dict(orient="records")
    }
