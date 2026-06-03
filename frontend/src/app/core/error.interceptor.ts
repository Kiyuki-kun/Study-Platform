import { Injectable } from '@angular/core';
import { HttpRequest, HttpHandler, HttpEvent, HttpInterceptor, HttpErrorResponse } from '@angular/common/http';
import { Observable, throwError } from 'rxjs';
import { catchError } from 'rxjs/operators';
import { AuthService } from '../services/auth.service';
import { Router } from '@angular/router';

@Injectable()
export class ErrorInterceptor implements HttpInterceptor {
  constructor(private authService: AuthService, private router: Router) {}

  intercept(request: HttpRequest<any>, next: HttpHandler): Observable<HttpEvent<any>> {
    return next.handle(request).pipe(
      catchError((error: HttpErrorResponse) => {
        if (error.status === 401) {
          // Unauthorized - clear tokens and redirect to login
          this.authService.logout().subscribe(
            () => this.router.navigate(['/auth/login']),
            () => {
              // If logout fails, still redirect
              localStorage.removeItem('access_token');
              localStorage.removeItem('refresh_token');
              this.router.navigate(['/auth/login']);
            }
          );
        } else if (error.status === 403) {
          // Forbidden - insufficient permissions
          console.error('Insufficient permissions');
        }
        return throwError(() => error);
      })
    );
  }
}
