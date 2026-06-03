# Angular Frontend Setup - Quick Start Guide

## 📋 Prerequisites

Before you begin, ensure you have:
- **Node.js** v14 or higher
- **npm** or **yarn** package manager
- **Angular CLI** installed globally
- **Backend API** running on port 8000

## 🚀 Quick Start

### Step 1: Install Angular CLI (if not already installed)
```bash
npm install -g @angular/cli@15
```

### Step 2: Navigate to frontend directory
```bash
cd Ai_assistant/frontend
```

### Step 3: Install dependencies
```bash
npm install
```

### Step 4: Verify backend is running
```bash
# Backend should be running on http://localhost:8000
curl http://localhost:8000/api/users/login/
```

### Step 5: Start development server
```bash
ng serve --open
```

This will:
- Compile the Angular application
- Start development server on `http://localhost:4200`
- Automatically open in your browser

## ✅ Verify Installation

Once the app loads:

1. **Login Page** should appear
2. Try registering a new account:
   - Choose a username
   - Enter password
   - Select role: Student or Teacher
3. After login, navigate to:
   - **Materials** - Browse study materials
   - **Quizzes** - Take an available quiz
   - **Progress** - View your dashboard

## 📁 Project Structure

```
frontend/
├── src/
│   ├── app/
│   │   ├── modules/         # Feature pages
│   │   ├── services/        # API integration
│   │   ├── core/           # Guards & interceptors
│   │   └── models/         # TypeScript interfaces
│   ├── environments/       # API configuration
│   ├── index.html         # Main HTML
│   └── main.ts            # Bootstrap file
├── package.json           # Dependencies
├── angular.json          # Angular config
└── tsconfig.json         # TypeScript config
```

## 🔧 Configuration

### API Endpoint
Edit `src/environments/environment.ts`:
```typescript
export const environment = {
  production: false,
  apiUrl: 'http://localhost:8000/api'  // Change if needed
};
```

## 📚 Available Scripts

```bash
# Development server
ng serve

# Build for production
ng build --configuration production

# Run unit tests
ng test

# Run e2e tests
ng e2e

# Lint the code
ng lint
```

## 🐛 Common Issues & Solutions

### Issue: "Cannot find module @angular/core"
```bash
npm install
```

### Issue: "Port 4200 is already in use"
```bash
ng serve --port 4300
```

### Issue: CORS errors from backend
- Ensure Django backend has CORS enabled
- Check API URL in environment.ts
- Verify backend is running

### Issue: Login not working
- Check network tab in DevTools
- Verify backend API endpoint
- Ensure user credentials are correct

## 🌐 Frontend Features

### 1. Authentication
- Register new account
- Login with credentials
- JWT token management
- Auto-logout

### 2. Materials Management
- Search materials by title
- Filter by difficulty level
- Bookmark favorites
- Track views

### 3. Quiz System
- Browse quizzes
- Timer-based quiz taking
- Question navigation
- Instant scoring
- Review answers

### 4. Progress Dashboard
- View learning stats
- Track study hours
- Monitor quiz performance
- View achievements
- Activity history

## 📱 Responsive Design

The application is fully responsive:
- Desktop: Full UI with all features
- Tablet: Optimized layout
- Mobile: Touch-friendly interface

## 🔐 Security

- JWT tokens stored in localStorage
- Automatic token injection in requests
- Protected routes require authentication
- Secure logout clears tokens

## 🎨 Styling

- **Bootstrap 5** for base styles
- **Custom CSS** for components
- **Gradient colors** for modern look
- **Responsive grid** for all screen sizes

## 📞 Support

If you encounter issues:
1. Check the browser console for errors
2. Verify backend is running
3. Clear browser cache and localStorage
4. Restart development server

## 🎓 Learning Resources

- [Angular Documentation](https://angular.io/docs)
- [Bootstrap Documentation](https://getbootstrap.com/docs)
- [RxJS Documentation](https://rxjs.dev)
- [TypeScript Documentation](https://www.typescriptlang.org/docs)

---

**Happy Learning! 🚀**
