import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { BehaviorSubject, Observable, tap } from 'rxjs';
import { Router } from '@angular/router';

@Injectable({ providedIn: 'root' })
export class AuthService {
  private base = 'http://localhost:5000/auth'; // 🔹 your gateway/auth-service endpoint
  private tokenKey = 'auth_token';
  private currentUser$ = new BehaviorSubject<any>(null);

  constructor(private http: HttpClient, private router: Router) {
    const token = localStorage.getItem(this.tokenKey);
    if (token) {
      this.currentUser$.next(this.decodeToken(token));
    }
  }

  /** Register user (Admin can assign roles) */
  register(user: {
    name: string;
    email: string;
    password: string;
    role?: string;
  }): Observable<{ token: string }> {
    return this.http
      .post<{ token: string }>(`${this.base}/register`, user)
      .pipe(tap((res) => this.setToken(res.token)));
  }

  /** Login */
  login(credentials: {
    email: string;
    password: string;
  }): Observable<{ token: string }> {
    return this.http
      .post<{ token: string }>(`${this.base}/login`, credentials)
      .pipe(tap((res) => this.setToken(res.token)));
  }

  /** Logout */
  logout(): void {
    localStorage.removeItem(this.tokenKey);
    this.currentUser$.next(null);
    this.router.navigate(['/login']);
  }

  /** Token getter */
  get token(): string | null {
    return localStorage.getItem(this.tokenKey);
  }

  /** Observable current user */
  get currentUser(): Observable<any> {
    return this.currentUser$.asObservable();
  }

  /** Get raw token */
  getToken(): string | null {
    return localStorage.getItem(this.tokenKey);
  }

  /** Extract role from JWT */
  getRole(): string | null {
    const token = this.getToken();
    if (!token) return null;

    try {
      const payload = JSON.parse(atob(token.split('.')[1]));
      return payload.role;
    } catch {
      return null;
    }
  }

  /** Role check */
  isAdmin(): boolean {
    return this.getRole() === 'admin';
  }

  /** Login check */
  isLoggedIn(): boolean {
    return !!this.getToken();
  }

  /** Save token & update currentUser */
  private setToken(token: string): void {
    localStorage.setItem(this.tokenKey, token);
    this.currentUser$.next(this.decodeToken(token));
  }

  /** Decode JWT */
  private decodeToken(token: string): any {
    try {
      return JSON.parse(atob(token.split('.')[1]));
    } catch {
      return null;
    }
  }
}
