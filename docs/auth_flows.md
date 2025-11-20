# Authentication Flows

## Overview
This API uses a **user identifier-based** authentication system. The API itself does not handle authentication directly - it expects a `user_id` to be provided with requests that track user activity.

---

## Recommended: Supabase Auth Integration

### 1. Setup Supabase Client

```javascript
import { createClient } from '@supabase/supabase-js'

const supabase = createClient(
  process.env.NEXT_PUBLIC_SUPABASE_URL,
  process.env.NEXT_PUBLIC_SUPABASE_ANON_KEY
)
```

### 2. User Registration Flow

```javascript
// Sign up new user
const { data, error } = await supabase.auth.signUp({
  email: userEmail,
  password: userPassword
})

if (error) {
  // Handle error
  console.error('Registration failed:', error.message)
  return
}

// User is now registered and logged in
const userId = data.user.email // or data.user.id
```

### 3. User Login Flow

```javascript
// Sign in existing user
const { data, error } = await supabase.auth.signInWithPassword({
  email: userEmail,
  password: userPassword
})

if (error) {
  // Handle error
  console.error('Login failed:', error.message)
  return
}

// Store user info for API calls
const userId = data.user.email // or data.user.id
localStorage.setItem('userId', userId)
```

### 4. Session Management

```javascript
// Check if user is logged in
const { data: { session } } = await supabase.auth.getSession()

if (session) {
  const userId = session.user.email
  // User is authenticated
} else {
  // Redirect to login
  router.push('/login')
}
```

### 5. Logout Flow

```javascript
// Sign out user
const { error } = await supabase.auth.signOut()

if (!error) {
  localStorage.removeItem('userId')
  router.push('/login')
}
```

---

## API Integration Pattern

### Making Authenticated Requests

```javascript
// Get user ID from session
const userId = getCurrentUserId() // Your auth helper function

// Example: Submit an answer
async function submitAnswer(problemId, answer) {
  const response = await fetch(`/api/problems/${problemId}/validate`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({
      user_id: userId,  // Required for tracking
      answer: answer,
      time_spent_seconds: calculateTimeSpent()
    })
  })
  
  return response.json()
}

// Example: Load dashboard
async function loadDashboard() {
  const userId = getCurrentUserId()
  
  const response = await fetch(`/api/dashboard/${userId}`)
  
  if (response.status === 404) {
    // New user with no activity
    return { isEmpty: true }
  }
  
  return response.json()
}
```

---

## React Context Example

```javascript
// AuthContext.js
import { createContext, useContext, useState, useEffect } from 'react'
import { supabase } from '@/lib/supabase'

const AuthContext = createContext()

export function AuthProvider({ children }) {
  const [user, setUser] = useState(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    // Check active session
    supabase.auth.getSession().then(({ data: { session } }) => {
      setUser(session?.user ?? null)
      setLoading(false)
    })

    // Listen for auth changes
    const { data: { subscription } } = supabase.auth.onAuthStateChange(
      (_event, session) => {
        setUser(session?.user ?? null)
      }
    )

    return () => subscription.unsubscribe()
  }, [])

  const value = {
    user,
    userId: user?.email || user?.id,
    signIn: (email, password) => supabase.auth.signInWithPassword({ email, password }),
    signUp: (email, password) => supabase.auth.signUp({ email, password }),
    signOut: () => supabase.auth.signOut(),
    loading
  }

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>
}

export const useAuth = () => {
  const context = useContext(AuthContext)
  if (!context) {
    throw new Error('useAuth must be used within AuthProvider')
  }
  return context
}
```

### Using the Auth Context

```javascript
// In your components
import { useAuth } from '@/contexts/AuthContext'

function ProblemPage({ problemId }) {
  const { userId, user } = useAuth()
  
  const handleSubmit = async (answer) => {
    if (!userId) {
      // Redirect to login
      return
    }
    
    const result = await fetch(`/api/problems/${problemId}/validate`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        user_id: userId,
        answer: answer
      })
    })
    
    // Handle result...
  }
  
  return (
    // Your component JSX
  )
}
```

---

## Protected Routes

### Next.js Middleware Example

```javascript
// middleware.js
import { createMiddlewareClient } from '@supabase/auth-helpers-nextjs'
import { NextResponse } from 'next/server'

export async function middleware(req) {
  const res = NextResponse.next()
  const supabase = createMiddlewareClient({ req, res })
  
  const { data: { session } } = await supabase.auth.getSession()
  
  // Protected routes
  if (!session && req.nextUrl.pathname.startsWith('/dashboard')) {
    return NextResponse.redirect(new URL('/login', req.url))
  }
  
  return res
}

export const config = {
  matcher: ['/dashboard/:path*', '/problems/:path*']
}
```

---

## Alternative: Custom JWT Auth

If you prefer custom JWT authentication:

### Backend Requirements

1. Add authentication dependency:
```bash
pip install python-jose[cryptography] passlib[bcrypt]
```

2. Create auth endpoints in your FastAPI app (not currently implemented)

3. Modify existing endpoints to require JWT token in headers

### Frontend Flow

```javascript
// Login and store token
const response = await fetch('/api/auth/login', {
  method: 'POST',
  body: JSON.stringify({ email, password })
})

const { access_token, user_id } = await response.json()
localStorage.setItem('token', access_token)
localStorage.setItem('userId', user_id)

// Use token in API calls
fetch('/api/problems/1/validate', {
  headers: {
    'Authorization': `Bearer ${localStorage.getItem('token')}`,
    'Content-Type': 'application/json'
  },
  body: JSON.stringify({
    user_id: localStorage.getItem('userId'),
    answer: 'my answer'
  })
})
```

---

## Security Considerations

### Current Implementation
⚠️ **Important**: The current API trusts the `user_id` provided in requests. This is suitable for:
- Development environments
- MVPs with Supabase Auth handling authentication
- Internal tools

### Production Recommendations

1. **Implement JWT validation**:
   - Verify tokens in backend middleware
   - Extract `user_id` from validated token, don't trust request body

2. **Add Row-Level Security (RLS) in Supabase**:
   ```sql
   -- Example RLS policy
   CREATE POLICY "Users can only see their own submissions"
   ON usersubmission
   FOR SELECT
   USING (auth.uid()::text = user_id);
   ```

3. **Use Supabase client for database access**:
   - Let Supabase handle RLS and auth
   - Alternatively, validate JWT tokens in FastAPI

4. **Rate limiting**:
   - Add rate limiting per user
   - Prevent abuse of submission endpoints

5. **Input validation**:
   - Already using Pydantic schemas ✓
   - Add additional sanitization for code submissions

---

## Environment Variables

Required for frontend:
```env
NEXT_PUBLIC_SUPABASE_URL=your-project-url
NEXT_PUBLIC_SUPABASE_ANON_KEY=your-anon-key
NEXT_PUBLIC_API_URL=http://127.0.0.1:8000
```

Required for backend:
```env
DATABASE_URL=postgresql://...
DEV_DATABASE_URL=sqlite:///./dev.db
```

---

## Testing Authentication

```javascript
// Test user authentication flow
describe('Auth Flow', () => {
  it('should sign up new user', async () => {
    const { data, error } = await supabase.auth.signUp({
      email: 'test@example.com',
      password: 'testpass123'
    })
    
    expect(error).toBeNull()
    expect(data.user).toBeDefined()
  })
  
  it('should submit answer with user_id', async () => {
    const response = await fetch('/api/problems/1/validate', {
      method: 'POST',
      body: JSON.stringify({
        user_id: 'test@example.com',
        answer: '2'
      })
    })
    
    expect(response.ok).toBe(true)
  })
})
```
