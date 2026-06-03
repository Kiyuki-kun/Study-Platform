import { NgModule } from '@angular/core';
import { CommonModule } from '@angular/common';
import { RouterModule } from '@angular/router';
import { ProgressDashboardComponent } from './progress-dashboard.component';

@NgModule({
  declarations: [ProgressDashboardComponent],
  imports: [
    CommonModule,
    RouterModule.forChild([
      { path: '', component: ProgressDashboardComponent }
    ])
  ]
})
export class ProgressModule { }
