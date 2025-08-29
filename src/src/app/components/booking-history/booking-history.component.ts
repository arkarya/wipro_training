import { Component, OnInit } from '@angular/core';
import { ApiService } from '../../services/api.service';
import { Booking } from '../../models/booking.model';
import { Router } from '@angular/router';

@Component({
  selector: 'app-booking-history',
  templateUrl: './booking-history.component.html',
})
export class BookingHistoryComponent implements OnInit {
  bookings: Booking[] = [];
  loading = false;
  constructor(private api: ApiService, private router: Router) {}

  ngOnInit() {
    this.load();
  }

  load() {
    this.loading = true;
    this.api.listBookings().subscribe({
      next: (b) => {
        this.bookings = b;
        this.loading = false;
      },
      error: () => (this.loading = false),
    });
  }

  edit(b: Booking) {
    this.router.navigate(['/booking/edit', b.id]);
  }

  delete(b: Booking) {
    if (!b.id) return;
    if (!confirm('Delete booking?')) return;
    this.api.deleteBooking(b.id).subscribe(() => this.load());
  }
}
