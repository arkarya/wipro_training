import { Component, OnInit } from '@angular/core';
import { FormBuilder, FormGroup, Validators } from '@angular/forms';
import { ApiService } from '../../services/api.service';
import { ActivatedRoute, Router } from '@angular/router';

@Component({
  selector: 'app-booking-crud',
  templateUrl: './booking-crud.component.html',
})
export class BookingCrudComponent implements OnInit {
  form!: FormGroup;
  isEdit = false;
  bookingId?: number;
  packageId?: number;

  constructor(
    private fb: FormBuilder,
    private api: ApiService,
    private route: ActivatedRoute,
    private router: Router
  ) {}

  ngOnInit() {
    this.form = this.fb.group({
      name: ['', [Validators.required, Validators.minLength(2)]],
      email: ['', [Validators.required, Validators.email]],
      phone: ['', [Validators.required, Validators.pattern('^[0-9]{10,15}$')]],
      guests: [1, [Validators.required, Validators.min(1)]],
      startDate: ['', Validators.required],
    });

    const idParam = this.route.snapshot.paramMap.get('id');
    const pkgParam = this.route.snapshot.paramMap.get('packageId');

    if (idParam) {
      this.isEdit = true;
      this.bookingId = Number(idParam);
      this.api
        .getBooking(this.bookingId)
        .subscribe((b) => this.form.patchValue(b));
    }
    if (pkgParam) {
      this.packageId = Number(pkgParam);
    }
  }

  submit() {
    if (this.form.invalid) {
      this.form.markAllAsTouched();
      return;
    }

    const payload = { ...this.form.value, packageId: this.packageId };

    if (this.isEdit && this.bookingId) {
      this.api
        .updateBooking(this.bookingId, payload)
        .subscribe(() => this.router.navigate(['/bookings']));
    } else {
      this.api
        .createBooking(payload)
        .subscribe(() => this.router.navigate(['/bookings']));
    }
  }

  get f() {
    return this.form.controls;
  }
}
