import { NgModule } from '@angular/core';
import { RouterModule, Routes } from '@angular/router';
import { PackageListComponent } from './components/package-list/package-list.component';
import { PackageDetailComponent } from './components/package-detail/package-detail.component';
import { BookingCrudComponent } from './components/booking-crud/booking-crud.component';
import { BookingHistoryComponent } from './components/booking-history/booking-history.component';
import { LoginComponent } from './components/auth/login/login.component';
import { RegisterComponent } from './components/auth/register/register.component';
import { AddPackageComponent } from './components/add-package/add-package.component';
import { AuthGuard } from './services/auth.guard';
import { AdminGuard } from './services/admin.guard';

const routes: Routes = [
  { path: '', component: PackageListComponent },
  { path: 'package/:id', component: PackageDetailComponent },
  { path: 'booking/new/:packageId', component: BookingCrudComponent },
  { path: 'booking/edit/:id', component: BookingCrudComponent },
  {
    path: 'bookings',
    component: BookingHistoryComponent,
    canActivate: [AuthGuard],
  },
  { path: 'login', component: LoginComponent },
  { path: 'register', component: RegisterComponent },
  {
    path: 'add-package',
    component: AddPackageComponent,
    canActivate: [AuthGuard, AdminGuard],
  },

  { path: '**', redirectTo: '' },
];

@NgModule({
  imports: [RouterModule.forRoot(routes)],
  exports: [RouterModule],
})
export class AppRoutingModule {}
