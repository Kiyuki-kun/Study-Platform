import { Injectable } from '@angular/core';
import { HttpClient, HttpParams } from '@angular/common/http';
import { Observable } from 'rxjs';
import {
  StudentProgress,
  Dashboard,
  LearningActivity,
  SubjectProgress,
  Achievement,
  LogActivityRequest
} from '../models/progress.model';

@Injectable({
  providedIn: 'root'
})
export class ProgressService {
  constructor(private http: HttpClient) {}

  // Progress
  getMyProgress(): Observable<StudentProgress> {
    return this.http.get<StudentProgress>(`http://127.0.0.1:8000/api/progress/my_progress/`);
  }

  getDashboard(): Observable<Dashboard> {
    return this.http.get<Dashboard>(`http://127.0.0.1:8000/api/progress/dashboard/`);
  }

  // Activities
  getActivities(): Observable<any> {
    return this.http.get<any>(`http://127.0.0.1:8000/api/activities/`);
  }

  getActivitiesByType(type: string): Observable<LearningActivity[]> {
    return this.http.get<LearningActivity[]>(`http://127.0.0.1:8000/api/activities/by_type/`, {
      params: new HttpParams().set('type', type)
    });
  }

  getWeeklySummary(): Observable<any> {
    return this.http.get<any>(`http://127.0.0.1:8000/api/activities/weekly_summary/`);
  }

  logActivity(data: LogActivityRequest): Observable<LearningActivity> {
    return this.http.post<LearningActivity>(`http://127.0.0.1:8000/api/activities/log_activity/`, data);
  }

  // Subject Progress
  getSubjectProgress(): Observable<SubjectProgress[]> {
    return this.http.get<SubjectProgress[]>(`http://127.0.0.1:8000/api/subject-progress/`);
  }

  getStrongestSubject(): Observable<SubjectProgress> {
    return this.http.get<SubjectProgress>(`http://127.0.0.1:8000/api/subject-progress/strongest_subject/`);
  }

  getWeakestSubject(): Observable<SubjectProgress> {
    return this.http.get<SubjectProgress>(`http://127.0.0.1:8000/api/subject-progress/weakest_subject/`);
  }

  // Achievements
  getAchievements(): Observable<Achievement[]> {
    return this.http.get<Achievement[]>(`http://127.0.0.1:8000/api/achievements/`);
  }
}
