import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

@Injectable({
  providedIn: 'root',
})
export class PackageService {
  private apiUrl = 'http://localhost:5000/packages'; // Gateway endpoint

  constructor(private http: HttpClient) {}

  addPackage(pkg: any): Observable<any> {
    return this.http.post(`${this.apiUrl}`, pkg);
  }

  getPackages(): Observable<any> {
    return this.http.get(this.apiUrl);
  }
}
