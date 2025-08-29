import { Component, OnInit } from '@angular/core';
import { ActivatedRoute, Router } from '@angular/router';
import { ApiService } from '../../services/api.service';
import { TravelPackage } from '../../models/package.model';

@Component({
  selector: 'app-package-detail',
  templateUrl: './package-detail.component.html',
})
export class PackageDetailComponent implements OnInit {
  pkg?: TravelPackage;
  loading = false;
  constructor(
    private route: ActivatedRoute,
    private api: ApiService,
    private router: Router
  ) {}

  ngOnInit() {
    const id = Number(this.route.snapshot.paramMap.get('id'));
    this.loading = true;
    this.api.getPackage(id).subscribe({
      next: (p) => {
        this.pkg = p;
        this.loading = false;
      },
      error: () => (this.loading = false),
    });
  }

  book() {
    if (this.pkg) {
      this.router.navigate(['/booking/new', this.pkg.id]);
    }
  }
}
