import { NgModule } from '@angular/core';
import { RouterModule, Routes } from '@angular/router';
import { MainMenuComponent } from './core/components/main-menu-component/main-menu-component';

const routes: Routes = [
  {path:'admin',component:MainMenuComponent,
    children:[
      {path:'',loadChildren:()=>import('./dashboard/dashboard-module').then(m=>m.DashboardModule)},
    ]
  },
  {path:'',redirectTo:'admin',pathMatch:'full'}
];

@NgModule({
  imports: [RouterModule.forRoot(routes)],
  exports: [RouterModule]
})
export class AppRoutingModule { }
