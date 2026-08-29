import { HttpClient } from '@angular/common/http';
import { computed, inject, Injectable, PLATFORM_ID, signal } from '@angular/core';
import { isPlatformBrowser } from '@angular/common';
import { Observable, tap } from 'rxjs';

export interface User {
  name: string;
  email: string;
}

const STORAGE_KEY = 'currentUser';

@Injectable({ providedIn: 'root' })
export class UserService {
  private readonly http = inject(HttpClient);
  private readonly isBrowser = isPlatformBrowser(inject(PLATFORM_ID));

  readonly currentUser = signal<User | null>(null);
  readonly loggedIn = computed(() => this.currentUser() !== null);

  constructor() {
    if (this.isBrowser) {
      try {
        this.currentUser.set(JSON.parse(localStorage.getItem(STORAGE_KEY) ?? 'null'));
      } catch {
        this.clear();
      }
    }
  }

  private persist(): void {
    if (!this.isBrowser) return;
    localStorage.setItem(STORAGE_KEY, JSON.stringify(this.currentUser()));
  }

  private clear(): void {
    if (!this.isBrowser) return;
    localStorage.removeItem(STORAGE_KEY);
  }

  register(name: string, email: string, password: string): Observable<User> {
    return this.http.post<User>('http://localhost:8000/api/users', { name, email, password }).pipe(
      tap((user) => {
        this.currentUser.set(user);
        this.persist();
      })
    );
  }

  login(email: string, password: string): Observable<User> {
    return this.http.post<User>('http://localhost:8000/api/login', { email, password }).pipe(
      tap((user) => {
        this.currentUser.set(user);
        this.persist();
      })
    );
  }

  logout(): void {
    this.currentUser.set(null);
    this.clear();
  }
}
