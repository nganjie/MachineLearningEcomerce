import { Injectable } from '@angular/core';
import { HttpClient, HttpHeaders } from '@angular/common/http';
import { GlobalService } from './global-service';
import { BehaviorSubject, map, Observable } from 'rxjs';
import { environment } from '../../environments/environment';
import { ApiResponsePaginate, Client, Customer, CustomerPrediction, DashboardStats, PaginateData, searchOption } from '../models/dashboard.model';

@Injectable({
  providedIn: 'root',
})
export class DashboardService extends GlobalService {
  constructor(private httpClient: HttpClient) {
    super(httpClient);
  }

  _clients$:BehaviorSubject<Client[]>=new BehaviorSubject<Client[]>([]);
  get clients$():Observable<Client[]>{
    return this._clients$.asObservable();
  }
  _customers$:BehaviorSubject<Customer[]>=new BehaviorSubject<Customer[]>([]);
  get customers$():Observable<Customer[]>{
    return this._customers$.asObservable();
  }

  getDashboardStats():Observable<DashboardStats> {
    return this.httpClient.get<DashboardStats>(`${environment.apiUrlFirst}/dashboard_stats`, this.headers).pipe(
      map((response: any) => {
        return response as DashboardStats;
      })
    );
  }

  getClientFromServer(paginateD: PaginateData = this.emptyPaginate){
    this.setLoading(true);
    let pagin = this.explosePaginationOption(paginateD);
    this.http.get<ApiResponsePaginate<Client[]>>(`${environment.apiUrlFirst}/rfm_clients?${pagin}`, this.headers).pipe(
      map(data=>{
        this.setLoading(false);
        this._clients$.next(data.body??[]);
        this._paginateData$.next({
          page: data?.page ?? 1,
          per_page: data?.per_page ?? 1,
          total: data?.total_pages ?? 1,
        });
      })
    ).subscribe();
  }
  getCustomerFromServer(paginateD: PaginateData = this.emptyPaginate){
    this.setLoading(true);
    let pagin = this.explosePaginationOption(paginateD);
    this.http.get<ApiResponsePaginate<Customer[]>>(`${environment.apiUrlFirst}/customers?${pagin}`, this.headers).pipe(
      map(data=>{
        this.setLoading(false);
        this._customers$.next(data.body??[]);
        this._paginateData$.next({
          page: data?.page ?? 1,
          per_page: data?.per_page ?? 1,
          total: data?.total_pages ?? 1,
        });
      })
    ).subscribe();
  }
  predireCustomer(id:string){
    this.setLoading(true);
     this.http.get<CustomerPrediction>(`${environment.apiUrlFirst}/predict/${id}`, this.headers).pipe(
      map(data=>{
        this.setLoading(false);
        this._customers$.next(this._customers$.getValue().map(c=>{
          if(c.customer_id===id){
            return {...c,Cluster:data.predicted_cluster};
          }
          return c;
        }));
      })
    ).subscribe();
  }
}