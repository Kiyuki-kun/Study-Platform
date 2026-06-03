import { NgModule } from '@angular/core';
import { RouterModule, Routes } from '@angular/router';
import { AuthGuard } from './core/auth.guard';

const routes: Routes = [
  { path: '', redirectTo: 'auth/login', pathMatch: 'full' },
  {
    path: 'auth',
    loadChildren: () => import('./modules/auth/auth.module').then(m => m.AuthModule)
  },
  {
    path: 'materials',
    loadChildren: () => import('./modules/materials/materials.module').then(m => m.MaterialsModule),
    canActivate: [AuthGuard]
  },
  {
    path: 'quizzes',
    loadChildren: () => import('./modules/quizzes/quizzes.module').then(m => m.QuizzesModule),
    canActivate: [AuthGuard]
  },
  {
    path: 'progress',
    loadChildren: () => import('./modules/progress/progress.module').then(m => m.ProgressModule),
    canActivate: [AuthGuard]
  },
  { path: '**', redirectTo: 'auth/login' }
];

@NgModule({
  imports: [RouterModule.forRoot(routes)],
  exports: [RouterModule]
})
export class AppRoutingModule { }
