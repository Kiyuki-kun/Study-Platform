import { NgModule } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { RouterModule } from '@angular/router';
import { QuizzesComponent } from './quizzes.component';
import { QuizPlayerComponent } from './quiz-player.component';

@NgModule({
  declarations: [QuizzesComponent, QuizPlayerComponent],
  imports: [
    CommonModule,
    FormsModule,
    RouterModule.forChild([
      { path: '', component: QuizzesComponent },
      { path: ':id', component: QuizPlayerComponent }
    ])
  ]
})
export class QuizzesModule { }
