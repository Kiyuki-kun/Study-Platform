import { Component, OnInit } from '@angular/core';
import { ProgressService } from '../../services/progress.service';
import { Dashboard, StudentProgress } from '../../models/progress.model';

@Component({
  selector: 'app-progress-dashboard',
  templateUrl: './progress-dashboard.component.html',
  styleUrls: ['./progress-dashboard.component.css']
})
export class ProgressDashboardComponent implements OnInit {
  dashboard!: Dashboard;
  progress!: StudentProgress;
  loading = false;

  constructor(private progressService: ProgressService) {}

  ngOnInit() {
    this.loadDashboard();
  }

  loadDashboard() {
    this.loading = true;
    this.progressService.getDashboard().subscribe(
      dashboard => {
        this.dashboard = dashboard;
        this.progress = dashboard.progress;
        this.loading = false;
      },
      error => {
        console.error(error);
        this.loading = false;
      }
    );
  }

  getStreakMessage() {
    if (this.progress.current_streak_days > 0) {
      return `🔥 ${this.progress.current_streak_days} day streak!`;
    }
    return 'Start your learning streak today!';
  }
}
