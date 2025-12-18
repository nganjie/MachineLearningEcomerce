import { Component, OnInit } from '@angular/core';
import { DashboardService } from '../../../services/dashboard-service';
import { Observable } from 'rxjs';
import { Client, Customer, PaginateData } from '../../../models/dashboard.model';
import { limit } from '../../../models/search-element.model';
import { PageEvent } from '@angular/material/paginator';

@Component({
  selector: 'app-predition',
  standalone: false,
  templateUrl: './predition.html',
  styleUrl: './predition.css',
})
export class Predition implements OnInit{
  loading$!: Observable<boolean>;
  itemsPerPage: number = 10;
  paginateData$!: Observable<PaginateData>;
  paginateData!: PaginateData;
  totaElement = 0;
  pageEvent!: PageEvent;
  pageArray: number[] = [];
  customers$!:Observable<Customer[]>;
  clusterSignifications: string[] = [
  "VIP et Fidèle",
  "Potentiel",
  "À risque",
  "Perdu et Standard"
]
  constructor(private dashboardService:DashboardService) { }
  ngOnInit(): void {
    this.customers$=this.dashboardService.customers$;
          this.customers$.subscribe(data=>{
            console.log(data);
          });
          this.dashboardService.getCustomerFromServer({page:1,per_page:5});
    this.paginateData$ = this.dashboardService.paginateData$;
    this.paginateData$.subscribe(data => {
      this.paginateData = data;
      this.totaElement = data.total ?? 0;
      this.generatePageArray();
    });
  }
  generatePageArray(): void {
    this.pageArray = [];
    for (let i = 5; i <= 50; i += 5) {
      this.pageArray.push(i);
    }
  }
  pageChange(event: PageEvent): PageEvent {
    this.itemsPerPage = event.pageSize;
    this.paginateData.page = event.pageIndex + 1;
    this.paginateData.per_page = this.itemsPerPage;
    this.applyFilters();
    return event;
  }
  applyFilters() {
    this.dashboardService.getClientFromServer(this.paginateData);
  }
  predire(id:string){
    this.dashboardService.predireCustomer(id);
  }
}
