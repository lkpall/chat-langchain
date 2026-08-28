import { Routes } from '@angular/router';

import { Chat } from './chat/chat';
import { Home } from './home/home';

export const routes: Routes = [
  { path: '', component: Home },
  { path: 'chat', component: Chat },
  { path: '**', redirectTo: '' },
];
