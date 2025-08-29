import { Component } from '@angular/core';
import { ActivatedRoute, Router } from '@angular/router';
import { Package } from 'src/app/models/package/package.module';
import { ApiService } from 'src/app/services/api.service';

@Component({
  selector: 'app-package-details',
  templateUrl: './package-details.component.html',
  styleUrls: ['./package-details.component.css']
})
export class PackageDetailsComponent {

  pkg?: Package;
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
