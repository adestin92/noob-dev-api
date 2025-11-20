# API Overview

## Base URL
```
Development: http://127.0.0.1:8000
Production: https://your-domain.com
```

## Authentication
All endpoints that modify user data require a `user_id` in the request body. This should be obtained from your authentication provider (Supabase Auth recommended).

### Admin Endpoints
Some endpoints require admin privileges and must include a valid JWT Bearer token in the `Authorization` header:
```
Authorization: Bearer <supabase_jwt_token>
```

Admin access is restricted to emails listed in the `ADMIN_EMAILS` environment variable. Admin-only endpoints include:
- `POST /problems`
- `PUT /problems/{problem_id}`
- `DELETE /problems/{problem_id}`
- `POST /lessons`
- `PUT /lessons/{lesson_id}`
- `DELETE /lessons/{lesson_id}`

**Error Response for Non-Admin Users**:
```json
{
  "detail": "Admin access required"
}
```

**Frontend Implementation**:
Use `GET /users/me` to check `is_admin` status and conditionally render admin UI:
```typescript
const { data } = await fetch('/users/me');
if (data.is_admin) {
  // Show admin dashboard, create/edit/delete buttons
}
```

---

## Endpoints

### **Users**

#### `POST /users/register`
Register a new user account.

**Request Body**:
```json
{
  "email": "user@example.com",
  "password": "secure_password"
}
```

**Response**:
```json
{
  "message": "User registered",
  "email": "user@example.com"
}
```

**Use Case**: User registration flow

---

#### `POST /users/login`
Login and receive authentication token.

**Request Body**:
```json
{
  "email": "user@example.com",
  "password": "secure_password"
}
```

**Response**:
```json
{
  "message": "Login successful",
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
}
```

**Use Case**: User authentication, obtain JWT token for protected endpoints

---

#### `GET /users/me`
Get current user information including admin status.

**Authentication**: Requires Bearer token

**Response**:
```json
{
  "id": "user-uuid",
  "email": "user@example.com",
  "is_admin": false
}
```

**Use Case**: Check if current user has admin privileges, display user info in frontend

**Important**: Use this endpoint to determine admin status for showing/hiding admin UI elements

---

#### `GET /users/profile`
Get detailed user profile information.

**Authentication**: Requires Bearer token

**Response**:
```json
{
  "id": "user-uuid",
  "email": "user@example.com",
  "created_at": "2025-11-18T14:32:15.123456"
}
```

**Use Case**: Display user profile page

---

### **Lessons**

#### `GET /lessons`
Get all lessons, optionally filtered by topic and/or difficulty.

**Query Parameters**:
- `topic` (optional, string): Filter by topic (e.g., "variables", "types", "operators")
- `difficulty` (optional, string): Filter by difficulty ("easy", "medium", "hard")

**Response**: Array of lesson summaries
```json
[
  {
    "id": 1,
    "title": "Introduction to Variables",
    "topic": "variables",
    "difficulty": "easy",
    "order": 1,
    "description": "Learn what variables are and how to create them in Python"
  }
]
```

**Use Case**: Display lesson catalog, filter lessons by topic/difficulty

**Examples**:
- `/lessons` - Get all lessons
- `/lessons?topic=variables` - Get all variable lessons
- `/lessons?topic=loops&difficulty=easy` - Get easy loop lessons

---

#### `GET /lessons/{lesson_id}`
Get a specific lesson by ID with full content.

**Parameters**:
- `lesson_id` (path, integer): The lesson ID

**Response**: Complete lesson object with sections
```json
{
  "id": 1,
  "title": "Introduction to Variables",
  "topic": "variables",
  "difficulty": "easy",
  "order": 1,
  "description": "Learn what variables are and how to create them in Python",
  "content": {
    "sections": [
      {
        "type": "text",
        "content": "Variables are containers for storing data values..."
      },
      {
        "type": "code",
        "content": "Creating your first variables",
        "code_example": {
          "language": "python",
          "code": "name = \"Alice\"\nage = 25",
          "explanation": "Variables are created by assigning a value...",
          "editable": false
        }
      },
      {
        "type": "tip",
        "content": "Variable names should be descriptive..."
      },
      {
        "type": "warning",
        "content": "Avoid using Python keywords as variable names..."
      }
    ]
  },
  "related_problems": [1, 2],
  "created_at": "2025-11-18T14:32:15.123456",
  "updated_at": "2025-11-18T14:32:15.123456"
}
```

**Content Section Types**:
- `text`: Explanatory text content
- `code`: Code example with explanation
- `tip`: Helpful tip or best practice
- `warning`: Important warning or gotcha
- `challenge`: Optional practice challenge

**Use Case**: Display full lesson content with interactive code examples

---

#### `GET /lessons/topic/{topic}`
Get all lessons for a specific topic, ordered by sequence.

**Parameters**:
- `topic` (path, string): Topic name (e.g., "variables", "functions", "loops")

**Response**: Array of lesson summaries for that topic, ordered by `order` field

**Use Case**: Topic-specific lesson list page

---

#### `POST /lessons` 🔒 Admin Only
Create a new lesson.

**Authentication**: Requires admin Bearer token

**Request Body**:
```json
{
  "title": "Lesson Title",
  "topic": "variables",
  "difficulty": "easy",
  "order": 1,
  "description": "Brief description",
  "content": {
    "sections": [...]
  },
  "related_problems": [1, 2, 3]
}
```

**Response**: Created lesson object

**Use Case**: Admin lesson management

---

#### `PUT /lessons/{lesson_id}` 🔒 Admin Only
Update an existing lesson.

**Authentication**: Requires admin Bearer token

**Parameters**:
- `lesson_id` (path, integer): The lesson ID

**Request Body**: Partial update object (only include fields to update)
```json
{
  "title": "Updated Title",
  "topic": "functions",
  "difficulty": "medium",
  "order": 5,
  "description": "Updated description",
  "content": {
    "sections": [...]
  },
  "related_problems": [1, 2, 3]
}
```

**Updatable Fields**:
- `title`, `description`
- `topic` (variables, types, operators, etc.)
- `difficulty` (easy, medium, hard)
- `order` (sequence number within topic)
- `content` (full lesson content with sections)
- `related_problems` (array of problem IDs)

**Response**: Updated lesson object

**Use Case**: Edit lesson content, fix typos, update examples, reorganize lesson order

---

#### `DELETE /lessons/{lesson_id}` 🔒 Admin Only
Delete a lesson.

**Authentication**: Requires admin Bearer token

**Parameters**:
- `lesson_id` (path, integer): The lesson ID

**Response**:
```json
{
  "message": "Lesson deleted successfully"
}
```

**Use Case**: Remove outdated or incorrect lessons

---

### **Problems**

#### `POST /problems` 🔒 Admin Only
Create a new problem.

**Authentication**: Requires admin Bearer token

**Request Body**:
```json
{
  "title": "Problem Title",
  "description": "Detailed problem description",
  "type": "Code",
  "category": "variables",
  "difficulty": "easy",
  "language": "python",
  "code_example": "# Write your solution here\n",
  "correct_answer": "expected_answer",
  "options": {
    "A": "Option A",
    "B": "Option B"
  }
}
```

**Required Fields**:
- `title`, `description`, `correct_answer`
- `type` (Multiple Choice, Short Answer, Code)
- `category` (variables, types, operators, etc.)
- `difficulty` (easy, medium, hard)

**Optional Fields**:
- `language` (defaults to "python")
- `code_example` (starter code)
- `options` (required for Multiple Choice type)

**Response**: Created problem object with assigned ID

**Use Case**: Admin creates new practice problems

---

#### `GET /problems`
Get all available coding problems.

**Response**: Array of problems with full details including starter code and metadata.

**Use Case**: Display problem catalog, filter by category/difficulty

---

#### `GET /problems/{problem_id}`
Get a single problem by ID.

**Parameters**:
- `problem_id` (path, integer): The problem ID

**Response**: Single problem object

**Use Case**: Load problem detail page

---

#### `POST /problems/{problem_id}/validate`
Submit an answer for validation and automatically track submission.

**Parameters**:
- `problem_id` (path, integer): The problem ID

**Request Body**:
```json
{
  "user_id": "string",
  "answer": "string",
  "time_spent_seconds": 45  // optional
}
```

**Response**:
```json
{
  "correct": true,
  "expected": null  // only populated if incorrect
}
```

**Side Effects**:
- Creates a `UserSubmission` record
- Updates `UserProgress` statistics
- Increments `problems_attempted` on first attempt
- Increments `problems_solved` on first correct answer

**Use Case**: Submit answer, get immediate feedback, track progress

---

#### `PUT /problems/{problem_id}` 🔒 Admin Only
Update an existing problem.

**Authentication**: Requires admin Bearer token

**Parameters**:
- `problem_id` (path, integer): The problem ID

**Request Body**: Partial update object (only include fields to update)
```json
{
  "title": "Updated Title",
  "description": "Updated description",
  "type": "Code",
  "category": "functions",
  "difficulty": "medium",
  "code_example": "def example():\n    pass",
  "correct_answer": "new answer"
}
```

**Updatable Fields**:
- `title`, `description`, `correct_answer`
- `type` (Multiple Choice, Short Answer, Code)
- `category` (variables, types, operators, etc.)
- `difficulty` (easy, medium, hard)
- `language` (python, javascript, etc.)
- `code_example` (starter code)
- `options` (for Multiple Choice problems)

**Response**: Updated problem object

**Use Case**: Fix typos, update problem content, adjust difficulty, change category/type

---

#### `DELETE /problems/{problem_id}` 🔒 Admin Only
Delete a problem.

**Authentication**: Requires admin Bearer token

**Parameters**:
- `problem_id` (path, integer): The problem ID

**Response**:
```json
{
  "message": "Problem deleted successfully"
}
```

**Use Case**: Remove outdated or incorrect problems

---

### **Dashboard**

#### `GET /dashboard/{user_id}`
Get comprehensive dashboard statistics for a user.

**Parameters**:
- `user_id` (path, string): User identifier

**Response**:
```json
{
  "user_id": "string",
  "total_attempted": 15,
  "total_solved": 12,
  "total_submissions": 23,
  "success_rate": 80.0,
  "by_category": {
    "category_name": {
      "attempted": 5,
      "solved": 4,
      "success_rate": 80.0
    }
  },
  "by_difficulty": {
    "easy": {
      "attempted": 8,
      "solved": 7,
      "success_rate": 87.5
    }
  },
  "recent_activity": [
    {
      "problem_id": 5,
      "problem_title": "Problem Title",
      "is_correct": true,
      "attempted_at": "2025-11-18T14:32:15.123456"
    }
  ],
  "streak_days": 5,
  "weakest_categories": ["loops", "oop"],
  "strongest_categories": ["variables", "strings"]
}
```

**Use Case**: Display user progress dashboard with charts and statistics

**Notes**:
- Returns 404 if user has no activity yet
- `weakest_categories` and `strongest_categories` only include categories with ≥2 attempts

---

#### `GET /dashboard/{user_id}/submissions`
Get detailed submission history for a user.

**Parameters**:
- `user_id` (path, string): User identifier
- `limit` (query, integer, default=50): Max submissions to return

**Response**: Array of submission objects
```json
[
  {
    "id": 123,
    "problem_id": 5,
    "submitted_answer": "answer text",
    "is_correct": true,
    "attempted_at": "2025-11-18T14:32:15.123456",
    "time_spent_seconds": 45
  }
]
```

**Use Case**: Submission history page, detailed analytics

---

## Error Responses

All endpoints return standard HTTP status codes:

- `200 OK`: Success
- `404 Not Found`: Resource not found (problem, user with no activity)
- `422 Unprocessable Entity`: Validation error (missing required fields)
- `500 Internal Server Error`: Server error

Error response format:
```json
{
  "detail": "Error message description"
}
```

---

## Rate Limiting
Currently not implemented. Consider adding rate limiting for production.

---

## CORS Configuration
Currently allows:
- `http://localhost:3000`
- `http://127.0.0.1:3000`

Update `app/main.py` to add production origins.

---

## Data Types

### Problem Types
- `Multiple Choice`: Multiple choice question (uses `options` field)
- `Short Answer`: Short answer
- `Code`: Code submission

### Lesson Content Section Types
- `text`: Explanatory text content
- `code`: Code example with explanation and optional interactive mode
- `tip`: Helpful tip or best practice (display with special styling)
- `warning`: Important warning or gotcha (display with alert styling)
- `challenge`: Optional practice challenge

### Difficulty Levels
- `easy`
- `medium`
- `hard`

### Topics/Categories
Current topics include:
- `variables`, `types`, `operators`, `strings`
- `data-structures`, `loops`, `functions`
- `comprehensions`, `oop`, `error-handling`
- `file-handling`, `modules`, `iterators-generators`
- `decorators`, `advanced`

### Lesson Topics
Lessons are organized by the same topics as problems, allowing seamless navigation between learning and practice.

---

## Best Practices

1. **Always include `user_id`** in submission requests
2. **Track time spent** for better analytics
3. **Handle 404 gracefully** for new users with no dashboard data
4. **Cache problem lists** on the frontend to reduce API calls
5. **Refresh dashboard** after successful submissions
6. **Use UTC timestamps** for all date/time operations
