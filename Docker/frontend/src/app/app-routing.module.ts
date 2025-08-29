import { NgModule } from '@angular/core';
import { RouterModule, Routes } from '@angular/router';
import { PackageComponent } from './package/package.component';
import { LoginComponent } from './login/login.component';
import { BookingsComponent } from './bookings/bookings.component';
import { BookingCrudComponent } from './components/booking-crud/booking-crud.component';

const routes: Routes = [
  {path : '', redirectTo :'/home', pathMatch : 'full'},
  {path : 'home', component : PackageComponent},
  {path : 'login', component : LoginComponent},
  {path : 'bookings', component: BookingsComponent},
  {path : 'packages', component: PackageComponent},
  {path : 'book', component: BookingCrudComponent},
  {path : '**', redirectTo : '/home', pathMatch : 'full'}
];

@NgModule({
  imports: [RouterModule.forRoot(routes)],
  exports: [RouterModule]
})
export class AppRoutingModule { }
