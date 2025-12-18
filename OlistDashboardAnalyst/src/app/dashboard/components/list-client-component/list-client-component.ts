import { Component, OnInit } from '@angular/core';
import { DashboardService } from '../../../services/dashboard-service';
import { Observable } from 'rxjs';
import { Client, PaginateData } from '../../../models/dashboard.model';
import { limit } from '../../../models/search-element.model';
import { PageEvent } from '@angular/material/paginator';

@Component({
  selector: 'app-list-client-component',
  standalone: false,
  templateUrl: './list-client-component.html',
  styleUrl: './list-client-component.css',
})
export class ListClientComponent implements OnInit{
  loading$!: Observable<boolean>;
  itemsPerPage: number = 10;
  paginateData$!: Observable<PaginateData>;
  paginateData!: PaginateData;
  totaElement = 0;
  pageEvent!: PageEvent;
  pageArray: number[] = [];
  clients$!:Observable<Client[]>
  constructor(private dashboardService:DashboardService) { }
  ngOnInit(): void {
    this.clients$=this.dashboardService.clients$;
          this.clients$.subscribe(data=>{
            console.log(data);
          });
          this.dashboardService.getClientFromServer({page:1,per_page:5});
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

}
