import { DecimalPipe } from '@angular/common';
import { Component, inject, OnInit, signal } from '@angular/core';
import { RouterLink } from '@angular/router';

import { Indicators, IndicatorsService } from '../indicators.service';

@Component({
  selector: 'app-home',
  imports: [RouterLink, DecimalPipe],
  templateUrl: './home.html',
  styleUrl: './home.scss',
})
export class Home implements OnInit {
  private readonly indicatorsService = inject(IndicatorsService);

  protected readonly indicators = signal<Indicators | null>(null);
  protected readonly error = signal<string | null>(null);

  ngOnInit(): void {
    this.indicatorsService.getIndicators().subscribe({
      next: (data) => this.indicators.set(data),
      error: () => this.error.set('Não foi possível carregar os indicadores. O backend está rodando?'),
    });
  }

  protected formatUptime(seconds: number): string {
    const hours = Math.floor(seconds / 3600);
    const minutes = Math.floor((seconds % 3600) / 60);
    const secs = seconds % 60;
    return [hours, minutes, secs].map((v) => String(v).padStart(2, '0')).join(':');
  }
}
