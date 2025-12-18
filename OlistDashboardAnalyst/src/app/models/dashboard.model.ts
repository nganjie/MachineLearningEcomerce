export interface DashboardStats {
  total_clients: number;
  total_revenue: number;
  total_orders: number;
  retention_rate: number;
  sales_evolution: Salesevolution[];
  product_categories: Productcategory[];
  rfm_summary: Rfmsummary;
}
export interface searchOption{
    name:string;
    value:any;
}
export interface ApiResponsePaginate<T>{
   page: number;
  per_page: number;
  total_clients: number;
  total_pages: number;
  body: T;
}
export interface Client {
  customer_id: string;
  Recency: number;
  Frequency: number;
  Monetary: number;
  R_score: number;
  F_score: number;
  m_score: number;
  RFM_score: number;
  Segment: string;
  Cluster: number;
  customer_unique_id: string;
  customer_zip_code_prefix: number;
  customer_city: string;
  customer_state: string;
}
interface Rfmsummary {
  total_clients: number;
  total_monetary: number;
  avg_order_value: number;
  clusters_summary: Clusterssummary[];
  segments_summary: Segmentssummary[];
}
interface Segmentssummary {
  Segment: string;
  monetary: number;
  num_clients: number;
}
interface Clusterssummary {
  Cluster: number;
  recency_mean: number;
  frequency_mean: number;
  monetary_mean: number;
  monetary_count: number;
}
interface Productcategory {
  category: string;
  total: number;
}
interface Salesevolution {
  order_purchase_timestamp: Orderpurchasetimestamp;
  total: number;
  month: string;
}
interface Orderpurchasetimestamp {
}
export interface PaginateData{
    page:number;
    per_page:number;
    total?:number;
}
export interface Customer {
  customer_id: string;
  customer_unique_id: string;
  customer_zip_code_prefix: number;
  customer_city: string;
  customer_state: string;
  Cluster?:number;
}
export interface CustomerPrediction {
  customer_id: string;
  Recency: number;
  Frequency: number;
  Monetary: number;
  predicted_cluster: number;
}