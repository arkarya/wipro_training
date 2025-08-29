import { Component } from '@angular/core';
import { FormBuilder, FormGroup, Validators } from '@angular/forms';
import { PackageService } from '../../services/package.service';
import { Router } from '@angular/router';

@Component({
  selector: 'app-add-package',
  templateUrl: './add-package.component.html',
  styleUrls: ['./add-package.component.css'],
})
export class AddPackageComponent {
  packageForm: FormGroup;

  constructor(
    private fb: FormBuilder,
    private packageService: PackageService,
    private router: Router
  ) {
    this.packageForm = this.fb.group({
      name: ['', Validators.required],
      destination: ['', Validators.required],
      price: [0, [Validators.required, Validators.min(1)]],
      slots: [0, [Validators.required, Validators.min(1)]],
    });
  }

  onSubmit() {
    if (this.packageForm.valid) {
      this.packageService.addPackage(this.packageForm.value).subscribe({
        next: (res) => {
          alert('Package added successfully!');
          this.router.navigate(['/packages']);
        },
        error: (err) => {
          console.error(err);
          alert('Error adding package');
        },
      });
    }
  }
}
