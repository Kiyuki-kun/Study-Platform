export interface User {
  id: number;
  username: string;
  email: string;
  role: 'student' | 'teacher';
  first_name: string;
  last_name: string;
}

export interface AuthResponse {
  access: string;
  refresh: string;
  user?: User;
}

export interface LoginRequest {
  username: string;
  password: string;
}

export interface RegisterRequest {
  username: string;
  email: string;
  password: string;
  password2: string;
  role: 'student' | 'teacher';
}

export interface PasswordResetRequest {
  email: string;
}

export interface PasswordResetConfirmRequest {
  uid: string;
  token: string;
  new_password: string;
  new_password2: string;
}

export interface ProfileUpdateRequest {
  first_name: string;
  last_name: string;
  email: string;
}

export interface ChangePasswordRequest {
  old_password: string;
  new_password: string;
}
