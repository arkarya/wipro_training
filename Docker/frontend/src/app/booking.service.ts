import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import { Booking } from './models/booking.model';
@Injectable({
  providedIn: 'root'
})
export class BookingService {
  private url = "http://localhost:5002/booking/users/"
  constructor(private http:HttpClient) { }

  getUserBookings(id:number) : Observable<Booking[]>{
    return this.http.get<Booking[]>(this.url + id)
  }

  bookPackage(){
    
  }
}
