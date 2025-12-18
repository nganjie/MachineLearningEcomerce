import { NgModule } from '@angular/core';
import { RouterModule, Routes } from '@angular/router';
import { MainDashboardComponent } from './components/main-dashboard-component/main-dashboard-component';
import { ListClientComponent } from './components/list-client-component/list-client-component';
import { Predition } from './components/predition/predition';

const routes: Routes = [
  {path:'dashboard',component:MainDashboardComponent},
  {path:'clients',component:ListClientComponent},
  {path:'predition',component:Predition},
  {path:'',redirectTo:'dashboard',pathMatch:'full'}
];

@NgModule({
  imports: [RouterModule.forChild(routes)],
  exports: [RouterModule]
})
export class DashboardRoutingModule { }
