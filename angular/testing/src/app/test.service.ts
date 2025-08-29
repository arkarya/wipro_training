import { Injectable } from '@angular/core';
import { Observable } from 'rxjs';
import { User } from './user';
import { HttpClient } from '@angular/common/http';
@Injectable({
  providedIn: 'root',
})
export class TestService {
  constructor(private http: HttpClient) {}
  mutliply(a: number, b: number): number {
    return a * b;
  }
  private url = 'https://jsonplaceholder.typicode.com/users/';
  getUser(id: number): Observable<User> {
    return this.http.get<User>(this.url + id);
  }
}
