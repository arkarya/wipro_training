import { Component } from '@angular/core';
import { FormBuilder, FormGroup, Validators } from '@angular/forms';
import { AuthService } from 'src/app/services/auth.service';
import { Router } from '@angular/router';

@Component({
  selector: 'app-register',
  templateUrl: './register.component.html',
  styleUrls: ['./register.component.css']
})
export class RegisterComponent {

  registerForm: FormGroup;
  submitted = false;
  error = '';
  success = '';

  constructor(
    private fb: FormBuilder,
    private authService: AuthService,
    private router: Router
  ) {
    this.registerForm = this.fb.group({
      name: ['', Validators.required],
      email: ['', [Validators.required, Validators.email]],
      phone: ['', Validators.required, Validators.minLength(10)],
      password: ['', Validators.required, Validators.minLength(8)],
      confirmPassword: ['', Validators.required]
    }, { validators: this.passwordMatchValidator });
  }

  // Access shortcut for template
  get f() {
    return this.registerForm.controls;
  }

  passwordMatchValidator(form: FormGroup) {
    const password = form.get('password')?.value;
    const confirm = form.get('confirmPassword')?.value;
    return password === confirm ? null : { passwordMismatch: true };
  }

  register() {
  this.submitted = true;
  this.error = '';
  this.success = '';

  if (this.registerForm.invalid) return;

  const { name, email, phone, password } = this.registerForm.value;

  this.authService.registerUser(name, email, phone, password).subscribe({
    next: () => {
      this.success = 'Registration successful!';
      setTimeout(() => this.router.navigate(['/login']), 2000);
    },
    error: err => {
      this.error = err.error?.message || 'Registration failed.';
    }
  });
}

}
