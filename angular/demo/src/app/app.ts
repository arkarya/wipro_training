import { Component, signal } from '@angular/core';
import { RouterOutlet } from '@angular/router';
import { Login } from './login/login';
import { Register } from './register/register';
import { FormsModule } from '@angular/forms';
@Component({
  selector: 'app-root',
  imports: [RouterOutlet, Login, Register, FormsModule],
  templateUrl: './app.html',
  styleUrl: './app.css',
})
export class App {
  name = 'Hemanth';
  desg = 'Developer';
  username = 'hemanth';
  isDisabled = false;
  protected readonly title = signal('demo');

  onSave() {
    console.log('Username is : ' + this.username);
  }
}
