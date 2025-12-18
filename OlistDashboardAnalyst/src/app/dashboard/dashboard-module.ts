import { NgModule } from '@angular/core';
import { CommonModule } from '@angular/common';

import { DashboardRoutingModule } from './dashboard-routing-module';
import { MainDashboardComponent } from './components/main-dashboard-component/main-dashboard-component';
import { BaseChartDirective, provideCharts, withDefaultRegisterables } from 'ng2-charts';
import { ListClientComponent } from './components/list-client-component/list-client-component';
import { MatPaginatorModule } from '@angular/material/paginator';
import { Predition } from './components/predition/predition';


@NgModule({
  declarations: [
    MainDashboardComponent,
    ListClientComponent,
    Predition
  ],
  imports: [
    CommonModule,
    DashboardRoutingModule,
    BaseChartDirective,
    MatPaginatorModule,
  ],
  providers: [provideCharts(withDefaultRegisterables())],

})
export class DashboardModule { }
