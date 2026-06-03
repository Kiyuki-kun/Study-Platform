export interface Quiz {
  id: number;
  title: string;
  description: string;
  author: number;
  author_name: string;
  subject: string;
  duration_minutes: number;
  max_attempts: number;
  passing_score: number;
  show_answers: boolean;
  shuffle_questions: boolean;
  is_published: boolean;
  created_at: string;
  updated_at: string;
  questions: Question[];
  total_points: number;
  user_attempts: number;
}

export interface Question {
  id: number;
  question_text: string;
  question_type: 'multiple_choice' | 'true_false' | 'short_answer';
  points: number;
  order: number;
  explanation: string;
  options: QuestionOption[];
}

export interface QuestionOption {
  id: number;
  text: string;
  order: number;
  is_correct?: boolean;
}

export interface QuizResponse {
  id: number;
  quiz: number;
  quiz_title: string;
  started_at: string;
  submitted_at?: string;
  score?: number;
  percentage?: number;
  is_passed: boolean;
  attempt_number: number;
  answers: StudentAnswer[];
}

export interface StudentAnswer {
  id: number;
  question: number;
  question_text: string;
  selected_option?: QuestionOption;
  text_answer?: string;
  is_correct: boolean;
  points_earned: number;
  correct_answer?: QuestionOption;
}

export interface QuizSubmission {
  quiz_response_id: number;
  answers: {
    question_id: number;
    selected_option_id?: number;
    text_answer?: string;
  }[];
}

export interface CreateQuizRequest {
  title: string;
  description: string;
  subject: string;
  duration_minutes: number;
  max_attempts: number;
  passing_score: number;
  show_answers: boolean;
  shuffle_questions: boolean;
  is_published: boolean;
}
