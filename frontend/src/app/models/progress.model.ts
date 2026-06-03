export interface StudentProgress {
  id: number;
  student: number;
  student_name: string;
  total_study_hours: number;
  total_materials_viewed: number;
  total_quizzes_taken: number;
  total_quizzes_passed: number;
  average_quiz_score: number;
  current_streak_days: number;
  longest_streak_days: number;
  last_activity?: string;
  pass_rate: number;
  created_at: string;
  updated_at: string;
}

export interface LearningActivity {
  id: number;
  activity_type: 'material_viewed' | 'material_bookmarked' | 'quiz_started' | 'quiz_submitted' | 'quiz_passed' | 'quiz_failed';
  activity_display: string;
  resource_type: 'material' | 'quiz';
  resource_id: number;
  resource_name: string;
  duration_minutes?: number;
  score?: number;
  notes?: string;
  timestamp: string;
}

export interface SubjectProgress {
  id: number;
  subject: string;
  materials_viewed: number;
  quizzes_taken: number;
  quizzes_passed: number;
  average_score: number;
  total_study_hours: number;
  last_studied?: string;
  pass_rate: number;
}

export interface Achievement {
  id: number;
  achievement_type: string;
  achievement_display: string;
  title: string;
  description: string;
  earned_at: string;
}

export interface Dashboard {
  progress: StudentProgress;
  recent_activities: LearningActivity[];
  subject_progress: SubjectProgress[];
  achievements: Achievement[];
  stats: DashboardStats;
}

export interface DashboardStats {
  this_week_hours: number;
  materials_to_review: number;
  next_quiz?: string;
}

export interface LogActivityRequest {
  activity_type: string;
  resource_type: 'material' | 'quiz';
  resource_id: number;
  resource_name: string;
  duration_minutes?: number;
  score?: number;
  notes?: string;
}
