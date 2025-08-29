import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import { TravelPackage } from '../models/package.model';
import { Booking } from '../models/booking.model';

@Injectable({ providedIn: 'root' })
export class ApiService {
  // replace with real backend URL
  private base = 'http://localhost:5000';

  constructor(private http: HttpClient) {}

  // Packages
  listPackages(q?: string): Observable<TravelPackage[]> {
    const url = q
      ? `${this.base}/packages?search=${encodeURIComponent(q)}`
      : `${this.base}/packages`;
    return this.http.get<TravelPackage[]>(url);
  }

  getPackage(id: number): Observable<TravelPackage> {
    return this.http.get<TravelPackage>(`${this.base}/packages/${id}`);
  }

  // Bookings
  listBookings(): Observable<Booking[]> {
    return this.http.get<Booking[]>(`${this.base}/bookings`);
  }

  getBooking(id: number): Observable<Booking> {
    return this.http.get<Booking>(`${this.base}/bookings/${id}`);
  }

  createBooking(b: Booking): Observable<Booking> {
    return this.http.post<Booking>(`${this.base}/bookings`, b);
  }

  updateBooking(id: number, b: Booking): Observable<Booking> {
    return this.http.put<Booking>(`${this.base}/bookings/${id}`, b);
  }

  deleteBooking(id: number) {
    return this.http.delete(`${this.base}/bookings/${id}`);
  }
}
