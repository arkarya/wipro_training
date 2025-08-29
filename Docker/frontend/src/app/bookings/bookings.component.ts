import { Component, OnInit } from '@angular/core';
import { BookingService } from '../booking.service';
import { Booking } from '../models/booking.model';

@Component({
  selector: 'app-bookings',
  templateUrl: './bookings.component.html',
  styleUrls: ['./bookings.component.css']
})
export class BookingsComponent implements OnInit {

  user_id = 1001
  bookings : Booking[] = []
  error = ''
  constructor(private booking:BookingService){}
  ngOnInit(){
    this.booking.getUserBookings(this.user_id).subscribe({
      next : data => this.bookings=data,
      error : err => this.error=err
    })
  }
}
