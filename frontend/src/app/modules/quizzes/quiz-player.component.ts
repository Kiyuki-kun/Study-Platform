import { Component, OnInit, OnDestroy } from '@angular/core';
import { ActivatedRoute, Router } from '@angular/router';
import { Subject } from 'rxjs';
import { takeUntil } from 'rxjs/operators';
import { QuizService } from '../../services/quiz.service';
import { Quiz, QuizResponse, QuizSubmission } from '../../models/quiz.model';

@Component({
  selector: 'app-quiz-player',
  templateUrl: './quiz-player.component.html',
  styleUrls: ['./quiz-player.component.css']
})
export class QuizPlayerComponent implements OnInit, OnDestroy {
  quiz!: Quiz;
  quizResponse!: QuizResponse;
  loading = false;
  submitted = false;
  currentQuestionIndex = 0;
  answers: { [key: number]: any } = {};
  timeRemaining = 0;
  timerInterval: any;
  errorMessage = '';
  private destroy$ = new Subject<void>();

  constructor(
    private quizService: QuizService,
    private route: ActivatedRoute,
    private router: Router
  ) {}

  ngOnInit() {
    const quizId = this.route.snapshot.params['id'];
    this.loadQuiz(quizId);
  }

  loadQuiz(id: number): void {
    this.loading = true;
    this.errorMessage = '';
    this.quizService.getQuizById(id)
      .pipe(takeUntil(this.destroy$))
      .subscribe(
        (quiz: Quiz) => {
          this.quiz = quiz;
          this.startQuiz();
          this.loading = false;
        },
        (error) => {
          console.error('Error loading quiz:', error);
          this.errorMessage = 'Failed to load quiz. Please try again.';
          this.loading = false;
        }
      );
  }

  startQuiz(): void {
    this.quizService.startQuiz(this.quiz.id)
      .pipe(takeUntil(this.destroy$))
      .subscribe(
        (response: QuizResponse) => {
          this.quizResponse = response;
          this.timeRemaining = this.quiz.duration_minutes * 60;
          // Initialize answers object for all questions
          this.quiz.questions.forEach(question => {
            if (!this.answers[question.id]) {
              this.answers[question.id] = {};
            }
          });
          this.startTimer();
        },
        (error) => {
          console.error('Error starting quiz:', error);
          this.errorMessage = 'Failed to start quiz. Please try again.';
        }
      );
  }

  startTimer(): void {
    this.timerInterval = setInterval(() => {
      this.timeRemaining--;
      if (this.timeRemaining === 0) {
        clearInterval(this.timerInterval);
        this.submitQuiz();
      }
    }, 1000);
  }

  get currentQuestion() {
    return this.quiz?.questions?.[this.currentQuestionIndex];
  }

  selectAnswer(optionId: number): void {
    if (this.currentQuestion?.id) {
      this.answers[this.currentQuestion.id] = { selected_option_id: optionId };
    }
  }

  enterTextAnswer(text: string): void {
    if (this.currentQuestion?.id) {
      this.answers[this.currentQuestion.id] = { text_answer: text };
    }
  }

  nextQuestion(): void {
    if (this.quiz && this.currentQuestionIndex < this.quiz.questions.length - 1) {
      this.currentQuestionIndex++;
    }
  }

  prevQuestion(): void {
    if (this.currentQuestionIndex > 0) {
      this.currentQuestionIndex--;
    }
  }

  submitQuiz(): void {
    clearInterval(this.timerInterval);
    const submission: QuizSubmission = {
      quiz_response_id: this.quizResponse.id,
      answers: Object.keys(this.answers).map((questionId: string) => ({
        question_id: parseInt(questionId, 10),
        ...this.answers[parseInt(questionId, 10)]
      }))
    };

    this.loading = true;
    this.errorMessage = '';
    this.quizService.submitQuiz(this.quiz.id, submission)
      .pipe(takeUntil(this.destroy$))
      .subscribe(
        (response: QuizResponse) => {
          this.quizResponse = response;
          this.submitted = true;
          this.loading = false;
        },
        (error) => {
          console.error('Error submitting quiz:', error);
          this.errorMessage = 'Failed to submit quiz. Please try again.';
          this.loading = false;
        }
      );
  }

  getMinutes(): number {
    return Math.floor(this.timeRemaining / 60);
  }

  getSeconds(): number {
    return this.timeRemaining % 60;
  }

  goToDashboard(): void {
    this.router.navigate(['/dashboard']);
  }

  trackByQuestionId(index: number, question: any): number {
    return question?.id || index;
  }

  trackByOptionId(index: number, option: any): number {
    return option?.id || index;
  }

  trackByAnswerId(index: number, answer: any): number {
    return answer?.id || index;
  }

  ngOnDestroy(): void {
    clearInterval(this.timerInterval);
    this.destroy$.next();
    this.destroy$.complete();
  }
}
