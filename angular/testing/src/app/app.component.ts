import { Component } from '@angular/core';
import { User } from './user';
import { TestService } from './test.service';

@Component({
  selector: 'app-root',
  templateUrl: './app.component.html',
  styleUrls: ['./app.component.css'],
})
export class AppComponent {
  title = 'testing';

  user: User = {
    id: 0,
    name: '',
    username: '',
    email: '',
  };
  error = '';
  constructor(private service: TestService) {}
  fetchUser(id: number) {
    this.service.getUser(id).subscribe({
      next: (data) => {
        (this.user.id = data.id),
          (this.user.name = data.name),
          (this.user.username = data.username),
          (this.user.email = data.email);
      },
      error: (err) => (this.error = err),
    });
  }

  greetings(name: string) {
    return 'Hello ' + name + ', Welcome to the testing project.';
  }
  greeting = this.greetings('Praveen');
}
