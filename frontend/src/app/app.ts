import { Component, HostListener, computed, inject, signal } from '@angular/core';
import { RouterLink, RouterLinkActive, RouterOutlet } from '@angular/router';

import { UserService } from './user.service';

@Component({
  selector: 'app-root',
  imports: [RouterOutlet, RouterLink, RouterLinkActive],
  templateUrl: './app.html',
  styleUrl: './app.scss'
})
export class App {
  protected readonly userService = inject(UserService);
  protected readonly menuOpen = signal(false);

  protected readonly initials = computed(() => {
    const user = this.userService.currentUser();
    return user ? user.name.trim().charAt(0).toUpperCase() : '';
  });

  protected toggleMenu(): void {
    this.menuOpen.update((open) => !open);
  }

  protected logout(): void {
    this.menuOpen.set(false);
    this.userService.logout();
  }

  @HostListener('document:click')
  protected closeMenuOnOutsideClick(): void {
    this.menuOpen.set(false);
  }
}
