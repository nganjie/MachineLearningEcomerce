import { NgModule } from '@angular/core';
import { CommonModule } from '@angular/common';
import { SidebardComponent } from './components/sidebard-component/sidebard-component';
import { TopbarComponent } from './components/topbar-component/topbar-component';
import { MainMenuComponent } from './components/main-menu-component/main-menu-component';
import { AppRoutingModule } from "../app-routing-module";
import { RouterOutlet } from '@angular/router';



@NgModule({
  declarations: [
    SidebardComponent,
    TopbarComponent,
    MainMenuComponent
  ],
  imports: [
    CommonModule,
    AppRoutingModule,
    RouterOutlet
],
  exports:[
    SidebardComponent,
    TopbarComponent,
    MainMenuComponent
  ]
})
export class CoreModule { }
