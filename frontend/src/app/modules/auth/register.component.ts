import { Component } from '@angular/core';
import { FormBuilder, FormGroup, Validators } from '@angular/forms';
import { Router } from '@angular/router';
import { AuthService } from '../../services/auth.service';

@Component({
  selector: 'app-register',
  templateUrl: './register.component.html',
  styleUrls: ['./register.component.css']
})
export class RegisterComponent {
  registerForm!: FormGroup;
  loading = false;
  submitted = false;
  error = '';

  constructor(
    private formBuilder: FormBuilder,
    private router: Router,
    private authService: AuthService
  ) {
    this.registerForm = this.formBuilder.group({
      username: ['', Validators.required],
      email: ['', [Validators.required, Validators.email]],
      password: ['', [Validators.required, Validators.minLength(8)]],
      password2: ['', Validators.required],
      role: ['student']
    });
  }

  get f() {
    return this.registerForm.controls;
  }

  onSubmit() {
    this.submitted = true;
    if (this.registerForm.invalid) return;

    if (this.registerForm.value.password !== this.registerForm.value.password2) {
      this.error = 'Passwords do not match';
      return;
    }

    this.loading = true;
    this.authService.register(this.registerForm.value).subscribe(
      () => {
        alert('Registration successful! Please login.');
        this.router.navigate(['/auth/login']);
      },
      error => {
        console.error('Registration error:', error);
        if (error.error) {
          // Handle different error response formats
          if (typeof error.error === 'string') {
            this.error = error.error;
          } else if (error.error.detail) {
            this.error = error.error.detail;
          } else if (error.error.username) {
            this.error = 'Username: ' + (Array.isArray(error.error.username) ? error.error.username.join(', ') : error.error.username);
          } else if (error.error.email) {
            this.error = 'Email: ' + (Array.isArray(error.error.email) ? error.error.email.join(', ') : error.error.email);
          } else if (error.error.password) {
            this.error = 'Password: ' + (Array.isArray(error.error.password) ? error.error.password.join(', ') : error.error.password);
          } else {
            this.error = JSON.stringify(error.error);
          }
        } else {
          this.error = error.statusText || 'Registration failed';
        }
        this.loading = false;
      }
    );
  }
}
