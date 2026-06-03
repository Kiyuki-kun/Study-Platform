import { Injectable } from '@angular/core';
import { HttpClient, HttpParams } from '@angular/common/http';
import { Observable } from 'rxjs';
import {
  Quiz,
  QuizResponse,
  QuizSubmission,
  CreateQuizRequest
} from '../models/quiz.model';

@Injectable({
  providedIn: 'root'
})
export class QuizService {

  constructor(private http: HttpClient) {}

  getQuizzes(): Observable<any> {
    return this.http.get<any>(`http://127.0.0.1:8000/api/quizzes/`);
  }

  getQuizById(id: number): Observable<Quiz> {
    return this.http.get<Quiz>(`http://127.0.0.1:8000/api/quizzes/${id}/`);
  }

  createQuiz(data: CreateQuizRequest): Observable<Quiz> {
    return this.http.post<Quiz>(`http://127.0.0.1:8000/api/quizzes/`, data);
  }

  updateQuiz(id: number, data: Partial<CreateQuizRequest>): Observable<Quiz> {
    return this.http.put<Quiz>(`http://127.0.0.1:8000/api/quizzes/${id}/`, data);
  }

  deleteQuiz(id: number): Observable<any> {
    return this.http.delete(`http://127.0.0.1:8000/api/quizzes/${id}/`);
  }

  startQuiz(id: number): Observable<QuizResponse> {
    return this.http.post<QuizResponse>(`http://127.0.0.1:8000/api/quizzes/${id}/start/`, {});
  }

  submitQuiz(id: number, submission: QuizSubmission): Observable<QuizResponse> {
    return this.http.post<QuizResponse>(`http://127.0.0.1:8000/api/quizzes/${id}/submit/`, submission);
  }

  getMyResults(quizId: number): Observable<QuizResponse[]> {
    return this.http.get<QuizResponse[]>(`http://127.0.0.1:8000/api/quizzes/${quizId}/my_results/`);
  }

  publishQuiz(id: number): Observable<any> {
    return this.http.post(`http://127.0.0.1:8000/api/quizzes/${id}/publish/`, {});
  }

  getQuizzesBySubject(subject: string): Observable<any> {
    return this.http.get<any>(`http://127.0.0.1:8000/api/quizzes/by_subject/`, {
      params: new HttpParams().set('subject', subject)
    });
  }
}
