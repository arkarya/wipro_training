import { Component } from '@angular/core';
import { FormsModule } from '@angular/forms';

@Component({
  selector: 'app-login',
  imports: [FormsModule],
  templateUrl: './login.html',
  styleUrl: './login.css',
})
export class Login {
  username: any = '';
  password: any = '';
  isValid = false;
  txt = '';
  validate() {
    if (this.username == 'admin' && this.password == 'admin') {
      this.isValid = true;
      window.alert('Login Success');
    } else {
      this.isValid = false;
      window.alert('Wrong username or password');
    }
  }
}
