# API Schemas

Complete data model and schema definitions for the API.

---

## Database Models

### **Problem**
Main problem/question model stored in the database.

```python
class Problem(SQLModel, table=True):
    id: Optional[int]                    # Primary key
    title: str                           # Problem title
    description: str                     # Problem description/instructions
    type: str                            # 'mcq', 'short', or 'code'
    options: Optional[Dict]              # JSON object for MCQ choices
    correct_answer: str                  # Expected answer
    category: str                        # Category (e.g., 'variables', 'strings')
    difficulty: str                      # 'easy', 'medium', 'hard'
    language: str                        # Programming language (e.g., 'python')
    starter_code: Optional[str]          # Code template for Monaco editor
```

**Example**:
```json
{
  "id": 1,
  "title": "Basic Variable Assignment",
  "description": "Variables in Python don't need type declarations...",
  "type": "mcq",
  "options": {"choices": ["5", "10", "15", "Error"]},
  "correct_answer": "5",
  "category": "variables",
  "difficulty": "easy",
  "language": "python",
  "starter_code": "x = 5\ny = x\nx = 10\nprint(y)"
}
```

---

### **UserSubmission**
Tracks individual problem attempts and submissions.

```python
class UserSubmission(SQLModel, table=True):
    id: Optional[int]                    # Primary key
    user_id: str                         # User identifier (email or auth ID)
    problem_id: int                      # Foreign key to Problem
    submitted_answer: str                # User's submitted answer
    is_correct: bool                     # Whether answer was correct
    attempted_at: datetime               # Timestamp of submission
    time_spent_seconds: Optional[int]    # Time spent on problem
```

**Example**:
```json
{
  "id": 123,
  "user_id": "user@example.com",
  "problem_id": 5,
  "submitted_answer": "10",
  "is_correct": true,
  "attempted_at": "2025-11-18T14:32:15.123456",
  "time_spent_seconds": 45
}
```

---

### **UserProgress**
Aggregated progress statistics per user.

```python
class UserProgress(SQLModel, table=True):
    id: Optional[int]                    # Primary key
    user_id: str                         # User identifier (unique, indexed)
    problems_attempted: int              # Unique problems tried
    problems_solved: int                 # Unique problems solved correctly
    total_submissions: int               # Total submissions (includes retries)
    last_activity: datetime              # Last submission timestamp
    streak_days: int                     # Consecutive days with activity
    created_at: datetime                 # Account creation timestamp
```

**Example**:
```json
{
  "id": 1,
  "user_id": "user@example.com",
  "problems_attempted": 15,
  "problems_solved": 12,
  "total_submissions": 23,
  "last_activity": "2025-11-18T14:32:15.123456",
  "streak_days": 5,
  "created_at": "2025-11-01T10:00:00.000000"
}
```

---

## API Schemas (Pydantic)

### **Problem Schemas**

#### ProblemRead
Response schema for problem endpoints.

```python
class ProblemRead(BaseModel):
    id: int
    title: str
    description: str
    type: str                            # 'mcq', 'short', 'code'
    options: Optional[Dict] = None       # Only for MCQ problems
    category: str
    difficulty: str
    language: str
    starter_code: Optional[str] = None
```

#### AnswerRequest
**Deprecated** - Use `SubmissionCreate` instead.

```python
class AnswerRequest(BaseModel):
    answer: str
```

#### AnswerResponse
Response after validating an answer.

```python
class AnswerResponse(BaseModel):
    correct: bool
    expected: Optional[str] = None       # Only populated if incorrect
```

**Example (correct)**:
```json
{
  "correct": true,
  "expected": null
}
```

**Example (incorrect)**:
```json
{
  "correct": false,
  "expected": "2"
}
```

---

### **Dashboard Schemas**

#### SubmissionCreate
Request schema for submitting answers.

```python
class SubmissionCreate(BaseModel):
    user_id: str                         # Required: user identifier
    answer: str                          # User's answer
    time_spent_seconds: Optional[int] = None
```

**Example**:
```json
{
  "user_id": "user@example.com",
  "answer": "2",
  "time_spent_seconds": 45
}
```

#### SubmissionResponse
Response schema for submission history.

```python
class SubmissionResponse(BaseModel):
    id: int
    problem_id: int
    submitted_answer: str
    is_correct: bool
    attempted_at: datetime
    time_spent_seconds: Optional[int] = None
```

#### CategoryStats
Statistics for a specific category.

```python
class CategoryStats(BaseModel):
    attempted: int                       # Unique problems attempted in category
    solved: int                          # Unique problems solved in category
    success_rate: float                  # Percentage (0-100)
```

**Example**:
```json
{
  "attempted": 5,
  "solved": 4,
  "success_rate": 80.0
}
```

#### DifficultyStats
Statistics for a specific difficulty level.

```python
class DifficultyStats(BaseModel):
    attempted: int                       # Unique problems attempted at difficulty
    solved: int                          # Unique problems solved at difficulty
    success_rate: float                  # Percentage (0-100)
```

#### RecentActivity
Recent submission activity item.

```python
class RecentActivity(BaseModel):
    problem_id: int
    problem_title: str
    is_correct: bool
    attempted_at: datetime
```

**Example**:
```json
{
  "problem_id": 5,
  "problem_title": "Variable Scope Understanding",
  "is_correct": true,
  "attempted_at": "2025-11-18T14:32:15.123456"
}
```

#### DashboardResponse
Complete dashboard response with all statistics.

```python
class DashboardResponse(BaseModel):
    user_id: str
    total_attempted: int                                    # Unique problems attempted
    total_solved: int                                       # Unique problems solved
    total_submissions: int                                  # All submissions (includes retries)
    success_rate: float                                     # Overall percentage
    by_category: Dict[str, CategoryStats]                   # Stats per category
    by_difficulty: Dict[str, DifficultyStats]               # Stats per difficulty
    recent_activity: List[RecentActivity]                   # Last 10 submissions
    streak_days: int                                        # Consecutive days
    weakest_categories: List[str]                           # Categories with lowest success rate
    strongest_categories: List[str]                         # Categories with highest success rate
```

**Example**:
```json
{
  "user_id": "user@example.com",
  "total_attempted": 15,
  "total_solved": 12,
  "total_submissions": 23,
  "success_rate": 80.0,
  "by_category": {
    "variables": {
      "attempted": 5,
      "solved": 4,
      "success_rate": 80.0
    },
    "strings": {
      "attempted": 4,
      "solved": 3,
      "success_rate": 75.0
    }
  },
  "by_difficulty": {
    "easy": {
      "attempted": 8,
      "solved": 7,
      "success_rate": 87.5
    },
    "medium": {
      "attempted": 5,
      "solved": 4,
      "success_rate": 80.0
    },
    "hard": {
      "attempted": 2,
      "solved": 1,
      "success_rate": 50.0
    }
  },
  "recent_activity": [
    {
      "problem_id": 5,
      "problem_title": "Variable Scope Understanding",
      "is_correct": true,
      "attempted_at": "2025-11-18T14:32:15.123456"
    }
  ],
  "streak_days": 5,
  "weakest_categories": ["loops", "oop"],
  "strongest_categories": ["variables", "strings"]
}
```

---

## Enumerations

### Problem Types
```python
PROBLEM_TYPES = ['mcq', 'short', 'code']
```

- **mcq**: Multiple choice question - uses `options.choices` array
- **short**: Short text answer - direct string comparison
- **code**: Code submission - requires execution/testing (future feature)

### Difficulty Levels
```python
DIFFICULTY_LEVELS = ['easy', 'medium', 'hard']
```

### Categories
```python
CATEGORIES = [
    'variables',
    'types',
    'operators',
    'strings',
    'data-structures',
    'loops',
    'functions',
    'comprehensions',
    'oop',
    'error-handling',
    'file-handling',
    'modules',
    'iterators-generators',
    'decorators',
    'advanced'
]
```

### Languages
```python
LANGUAGES = ['python', 'javascript', 'java', 'cpp', 'typescript']
```
Currently only Python problems are seeded.

---

## Validation Rules

### Problem Validation
- `title`: Required, non-empty string
- `description`: Required, non-empty string
- `type`: Must be one of: 'mcq', 'short', 'code'
- `options`: Required if `type` is 'mcq', must have `choices` array
- `correct_answer`: Required, non-empty string
- `category`: Required, non-empty string
- `difficulty`: Required, must be 'easy', 'medium', or 'hard'
- `language`: Required, defaults to 'python'

### Submission Validation
- `user_id`: Required, non-empty string
- `answer`: Required, non-empty string
- `time_spent_seconds`: Optional, must be positive integer if provided

---

## Database Relationships

```
Problem (1) ←→ (N) UserSubmission
    ↓
UserSubmission (N) → (1) UserProgress (via user_id)
```

### Foreign Keys
- `UserSubmission.problem_id` → `Problem.id`

### Indexes
- `UserProgress.user_id` (unique index)
- `UserSubmission.user_id` (implicit)
- `UserSubmission.problem_id` (implicit foreign key index)

---

## Response Status Codes

| Code | Description | When |
|------|-------------|------|
| 200 | OK | Successful GET or POST |
| 404 | Not Found | Problem doesn't exist, or user has no activity |
| 422 | Unprocessable Entity | Validation error in request body |
| 500 | Internal Server Error | Database error or unexpected exception |

---

## TypeScript Definitions

For frontend TypeScript projects:

```typescript
// Problem types
export type ProblemType = 'mcq' | 'short' | 'code'
export type Difficulty = 'easy' | 'medium' | 'hard'

export interface Problem {
  id: number
  title: string
  description: string
  type: ProblemType
  options?: { choices: string[] }
  category: string
  difficulty: Difficulty
  language: string
  starter_code?: string
}

// Submission types
export interface SubmissionCreate {
  user_id: string
  answer: string
  time_spent_seconds?: number
}

export interface SubmissionResponse {
  id: number
  problem_id: number
  submitted_answer: string
  is_correct: boolean
  attempted_at: string
  time_spent_seconds?: number
}

export interface AnswerResponse {
  correct: boolean
  expected?: string
}

// Dashboard types
export interface CategoryStats {
  attempted: number
  solved: number
  success_rate: number
}

export interface DifficultyStats {
  attempted: number
  solved: number
  success_rate: number
}

export interface RecentActivity {
  problem_id: number
  problem_title: string
  is_correct: boolean
  attempted_at: string
}

export interface DashboardResponse {
  user_id: string
  total_attempted: number
  total_solved: number
  total_submissions: number
  success_rate: number
  by_category: Record<string, CategoryStats>
  by_difficulty: Record<string, DifficultyStats>
  recent_activity: RecentActivity[]
  streak_days: number
  weakest_categories: string[]
  strongest_categories: string[]
}
```
