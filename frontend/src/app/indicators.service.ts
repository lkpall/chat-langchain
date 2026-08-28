import { HttpClient } from '@angular/common/http';
import { inject, Injectable } from '@angular/core';
import { Observable } from 'rxjs';

export interface Indicators {
  usage: {
    total_conversations: number;
    total_messages: number;
    avg_response_time_ms: number;
    tokens_used: number;
  };
  realtime: {
    stream_requests: number;
    lines_streamed: number;
  };
  system: {
    status: string;
    uptime_seconds: number;
    model: string;
  };
}

@Injectable({ providedIn: 'root' })
export class IndicatorsService {
  private readonly http = inject(HttpClient);

  getIndicators(): Observable<Indicators> {
    return this.http.get<Indicators>('http://localhost:8000/api/indicators');
  }
}
