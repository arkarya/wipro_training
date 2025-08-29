import { Component, OnInit } from '@angular/core';
import { ApiService } from '../../services/api.service';
import { Package } from '../../models/package/package.module';
import { Router } from '@angular/router';

@Component({
  selector: 'app-package-list',
  templateUrl: './package-list.component.html',
})
export class PackageListComponent implements OnInit {
  packages: Package[] = [];
  query = '';
  loading = false;
  error = '';

  constructor(private api: ApiService, private router: Router) {}

  ngOnInit() {
    this.load();
  }

  load() {
    this.loading = true;
    this.api.listPackages(this.query).subscribe({
      next: (data) => {
        this.packages = data;
        this.loading = false;
      },
      error: (e) => {
        this.error = 'Failed to load packages';
        this.loading = false;
        console.log(e)
      },
    });
  }

  view(pkg: Package) {
    this.router.navigate(['/package', pkg.id]);
  }
}
