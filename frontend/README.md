# AI Learning Platform - Frontend

A complete Angular-based learning management system frontend with integrated authentication, study materials management, quiz system, and progress tracking.

## Project Structure

```
src/
├── app/
│   ├── core/                    # Security & auth
│   │   ├── auth.guard.ts       # Route protection
│   │   └── jwt.interceptor.ts  # Token injection
│   ├── models/                  # TypeScript interfaces
│   │   ├── user.model.ts
│   │   ├── material.model.ts
│   │   ├── quiz.model.ts
│   │   └── progress.model.ts
│   ├── services/                # API communication
│   │   ├── auth.service.ts
│   │   ├── material.service.ts
│   │   ├── quiz.service.ts
│   │   └── progress.service.ts
│   ├── shared/                  # Shared components
│   │   └── navbar/
│   ├── modules/                 # Feature modules
│   │   ├── auth/               # Login & Register
│   │   ├── materials/          # Study Materials
│   │   ├── quizzes/            # Quiz System
│   │   └── progress/           # Progress Dashboard
│   ├── app.module.ts           # Root module
│   ├── app-routing.module.ts   # Routes config
│   ├── app.component.ts        # Root component
│   └── app.component.html
├── environments/
│   ├── environment.ts          # Dev config
│   └── environment.prod.ts     # Prod config
├── index.html
├── main.ts                     # Bootstrap file
├── styles.css                  # Global styles
└── ...
```

## Features

### 1. **Authentication Module** 🔐
- User registration with role selection (Student/Teacher)
- Secure login with JWT tokens
- Token refresh & logout functionality
- Protected routes with AuthGuard
- Auto-logout on token expiration

### 2. **Study Materials Management** 📖
- Browse study materials with search & filter
- Filter by difficulty level (Easy, Medium, Hard)
- Bookmark materials for later
- View tracking and popularity sorting
- Material preview & downloads

### 3. **Quiz & Assessment System** ✏️
- Browse available quizzes
- Full-featured quiz player with:
  - Question navigation (previous/next)
  - Real-time countdown timer
  - Progress indicator
  - Multiple question types support
  - Immediate score display
  - Answer review after submission

### 4. **Progress Tracking & Analytics** 📊
- Personal dashboard with key metrics:
  - Total study hours
  - Materials viewed count
  - Quizzes completed
  - Pass rate percentage
  - Current learning streak
- Subject-wise progress breakdown
- Achievement/Badge system
- Activity feed with timestamps
- Performance trends

## Installation & Setup

### Prerequisites
- Node.js (v14+)
- Angular CLI (`npm install -g @angular/cli`)
- Backend API running on `http://localhost:8000`

### Installation Steps

1. **Install dependencies:**
   ```bash
   npm install
   ```

2. **Configure API endpoint** (if needed):
   - Edit `src/environments/environment.ts`
   - Update `apiUrl` to match your backend

3. **Start development server:**
   ```bash
   ng serve --open
   ```
   - App opens at `http://localhost:4200`

4. **Build for production:**
   ```bash
   ng build --configuration production
   ```

## API Integration

### Endpoints Used

**Authentication:**
- `POST /api/users/register/` - Create account
- `POST /api/users/login/` - Login
- `POST /api/users/logout/` - Logout
- `GET /api/users/current_user/` - Get current user

**Materials:**
- `GET /api/materials/` - List materials
- `POST /api/materials/{id}/bookmark/` - Bookmark material
- `POST /api/materials/{id}/record_view/` - Track view

**Quizzes:**
- `GET /api/quizzes/` - List quizzes
- `POST /api/quizzes/{id}/start_quiz/` - Start quiz
- `POST /api/quizzes/{id}/submit_responses/` - Submit answers

**Progress:**
- `GET /api/progress/dashboard/` - Get dashboard data
- `GET /api/progress/activities/` - Get activity feed
- `GET /api/progress/achievements/` - Get achievements

## Component Architecture

### Authentication Components
- **LoginComponent**: Email/password login form
- **RegisterComponent**: Registration with role selection

### Materials Components
- **MaterialsComponent**: Browse, search, filter, and bookmark materials

### Quizzes Components
- **QuizzesComponent**: List available quizzes
- **QuizPlayerComponent**: Full quiz interface with timer

### Progress Components
- **ProgressDashboardComponent**: Analytics and metrics display

## Service Layer

All API communication through dedicated services:
- **AuthService**: Authentication & user management
- **MaterialService**: Study materials CRUD
- **QuizService**: Quiz operations & submissions
- **ProgressService**: Analytics & dashboard data

## Security Features

1. **JWT Authentication**
   - Auto-injection via interceptor
   - Stored in localStorage
   - Automatic token refresh

2. **Route Guards**
   - AuthGuard protects authenticated routes
   - Redirect to login if unauthorized

3. **CORS Configuration**
   - Backend allows requests from `localhost:4200`

## Styling

- **Bootstrap 5** - Base CSS framework
- **Custom CSS** - Module-specific styling
- **Responsive Design** - Mobile-friendly layouts
- **Gradient Accents** - Modern UI with purple gradients

## Development

### Running Tests
```bash
ng test
```

### Linting
```bash
ng lint
```

### Build & Deploy
```bash
ng build --configuration production
# Output: dist/ai-learning-frontend/
```

## Environment Variables

Create `.env` file (if needed):
```
NG_APP_API_URL=http://localhost:8000/api
NG_APP_ENV=development
```

## Troubleshooting

### CORS Errors
- Ensure backend is running on port 8000
- Check CORS_ALLOWED_ORIGINS in Django settings

### Token Not Working
- Check localStorage in DevTools
- Verify JWT interceptor is registered
- Check token format: `Bearer <token>`

### Quiz Timer Not Working
- Ensure time is synced on server
- Check browser console for errors

## Future Enhancements

- [ ] Offline mode with service workers
- [ ] WebSocket for real-time updates
- [ ] Advanced analytics charts
- [ ] Mobile app with Cordova
- [ ] Dark theme support
- [ ] Multi-language support
- [ ] Video integration for materials

## Contributing

Pull requests welcome! Please follow Angular style guide.

## License

MIT License

## Support

For issues or questions, contact the development team.

---

**Built with:** Angular 15, TypeScript, Bootstrap 5, RxJS
