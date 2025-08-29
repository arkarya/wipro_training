import { Component } from '@angular/core';
import { User } from './user';
import { UserService } from './user.service';
import { FormsModule } from '@angular/forms';

@Component({
  selector: 'app-root',
  templateUrl: './app.component.html',
  styleUrls: ['./app.component.css'],
})
export class AppComponent {
  title = 'rest';
  user: User = {
    id: null,
    name: null,
    username: null,
    email: null,
  };
  error = '';
  constructor(private service: UserService) {}
  fetchUser() {
    this.service.getUser(this.user.id).subscribe({
      next: (data) => this.user = data,
      error: (err) => this.error = err,
    });
  }
}
