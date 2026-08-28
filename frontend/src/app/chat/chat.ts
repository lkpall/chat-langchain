import { Component, signal } from '@angular/core';
import { FormsModule } from '@angular/forms';

interface ChatMessage {
  author: 'user' | 'agent';
  text: string;
}

@Component({
  selector: 'app-chat',
  imports: [FormsModule],
  templateUrl: './chat.html',
  styleUrl: './chat.scss',
})
export class Chat {
  protected readonly messages = signal<ChatMessage[]>([]);
  protected input = '';
  protected readonly streaming = signal(false);

  protected async send(): Promise<void> {
    const text = this.input.trim();
    if (!text || this.streaming()) {
      return;
    }

    this.messages.update((messages) => [...messages, { author: 'user', text }]);
    this.input = '';
    this.streaming.set(true);

    const response = await fetch('http://localhost:8000/api/stream');
    const reader = response.body!.getReader();
    const decoder = new TextDecoder();
    let pending = '';

    while (true) {
      const { done, value } = await reader.read();
      if (done) {
        this.appendPending(pending, true);
        break;
      }
      pending += decoder.decode(value, { stream: true });
      pending = this.appendPending(pending, false);
    }

    this.streaming.set(false);
  }

  /** Appends completed lines to the last agent message; returns the remainder. */
  private appendPending(pending: string, flush: boolean): string {
    const lines = pending.split('\n');
    const complete = flush ? lines : lines.slice(0, -1);
    const remainder = flush ? '' : lines[lines.length - 1];

    const chunk = complete.join('\n').trim();
    if (chunk) {
      this.messages.update((messages) => {
        const last = messages[messages.length - 1];
        if (last?.author === 'agent') {
          return [...messages.slice(0, -1), { author: 'agent', text: last.text + '\n' + chunk }];
        }
        return [...messages, { author: 'agent', text: chunk }];
      });
    }

    return remainder;
  }
}
