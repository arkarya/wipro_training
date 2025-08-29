import { Component } from '@angular/core';
import { Router } from '@angular/router';
import { FormsModule } from '@angular/forms';
@Component({
  selector: 'app-login',
  templateUrl: './login.component.html',
  styleUrls: ['./login.component.css'],
})
export class LoginComponent {
  username: any = '';
  password: any = '';
  constructor(private router: Router) {}
  validate() {
    if (this.username === 'admin' && this.password === 'admin')
      this.router.navigate(['display']);
    else this.router.navigate(['login']);
  }
}
