import { HttpClient, HttpHeaders } from '@angular/common/http';
import { Injectable } from '@angular/core';
import { PaginateData, searchOption } from '../models/dashboard.model';
import { BehaviorSubject, Observable } from 'rxjs';

@Injectable({
  providedIn: 'root',
})
export class GlobalService {
  headers!:{headers:HttpHeaders};
  constructor(protected http:HttpClient){
    }
  tokenType  = 'Bearer ';
  lastLoaded=0
  _paginateData$=new BehaviorSubject<PaginateData>({
        page:1,
        per_page:5,
        total:1
    })
    emptyPaginate={ page:0,
        per_page:10}
    get paginateData$():Observable<PaginateData>{
        return this._paginateData$.asObservable();
    }
     explosePaginationOption(data:PaginateData):string{
        let options=`per_page=${data.per_page}&page=${data.page}`;
        return options;
    }
  exploseSearchOption(searchOptions:searchOption[]):string{
        let stringSearch='';
        
        searchOptions.forEach(s=>{
            //console.log(s.value)
            if(s.value==0||s.value){
                if(stringSearch===''){
                    stringSearch+=`${s.name}=${s.value}`;
                }else{
                    stringSearch+=`&${s.name}=${s.value}`;
                }
                
            }
        })
        console.log(stringSearch)
        return stringSearch;
      }
      private _loading$ =new BehaviorSubject<boolean>(false)
      get loading$():Observable<boolean>{
        return this._loading$.asObservable();
      }
      setLoading(loading:boolean){
        this._loading$.next(loading);
      }
    
}
