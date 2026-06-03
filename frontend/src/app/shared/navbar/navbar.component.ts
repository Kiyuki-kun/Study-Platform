import { Component } from '@angular/core';
import { AuthService } from '../../services/auth.service';
import { Router } from '@angular/router';

@Component({
  selector: 'app-navbar',
  templateUrl: './navbar.component.html',
  styleUrls: ['./navbar.component.css']
})
export class NavbarComponent {
  username = '';

  constructor(private authService: AuthService, private router: Router) {
    this.username = localStorage.getItem('username') || 'User';
  }

  logout() {
    this.authService.logout().subscribe(
      () => {
        localStorage.removeItem('token');
        localStorage.removeItem('username');
        this.router.navigate(['/auth/login']);
      }
    );
  }
}
