import { Routes } from '@angular/router';

import { Chat } from './chat/chat';
import { Home } from './home/home';
import { Login } from './login/login';

export const routes: Routes = [
  { path: '', component: Home },
  { path: 'chat', component: Chat },
  { path: 'login', component: Login },
  { path: '**', redirectTo: '' },
];
