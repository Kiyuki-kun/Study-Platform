import { Component, OnInit } from '@angular/core';
import { QuizService } from '../../services/quiz.service';
import { Quiz } from '../../models/quiz.model';
import { Router } from '@angular/router';

@Component({
  selector: 'app-quizzes',
  templateUrl: './quizzes.component.html',
  styleUrls: ['./quizzes.component.css']
})
export class QuizzesComponent implements OnInit {
  quizzes: Quiz[] = [];
  loading = false;

  constructor(private quizService: QuizService, private router: Router) {}

  ngOnInit() {
    this.loadQuizzes();
  }

  loadQuizzes() {
    this.loading = true;
    this.quizService.getQuizzes().subscribe(
      response => {
        this.quizzes = response.results || response;
        this.loading = false;
      }
    );
  }

  startQuiz(quizId: number) {
    this.router.navigate(['/quiz', quizId]);
  }
}
