"""
Quick test script to verify dashboard functionality
"""
import requests

BASE_URL = "http://127.0.0.1:8000"

# Test 1: Submit some answers to create data
print("=== Testing Submission Tracking ===")
test_user = "test_user@example.com"

# Submit answer to problem 1 (correct - answer is "5")
response = requests.post(
    f"{BASE_URL}/problems/1/validate",
    json={
        "user_id": test_user,
        "answer": "5",
        "time_spent_seconds": 30
    }
)
print(f"Submission 1: {response.status_code} - {response.json()}")

# Submit answer to problem 2 (correct - answer is "total_count")
response = requests.post(
    f"{BASE_URL}/problems/2/validate",
    json={
        "user_id": test_user,
        "answer": "total_count",
        "time_spent_seconds": 45
    }
)
print(f"Submission 2: {response.status_code} - {response.json()}")

# Submit answer to problem 3 (incorrect first try)
response = requests.post(
    f"{BASE_URL}/problems/3/validate",
    json={
        "user_id": test_user,
        "answer": "hello",
        "time_spent_seconds": 60
    }
)
print(f"Submission 3 (wrong): {response.status_code} - {response.json()}")

# Submit answer to problem 3 again (correct - answer is "1, 2, 3")
response = requests.post(
    f"{BASE_URL}/problems/3/validate",
    json={
        "user_id": test_user,
        "answer": "1, 2, 3",
        "time_spent_seconds": 20
    }
)
print(f"Submission 3 (correct): {response.status_code} - {response.json()}")

# Test 2: Get dashboard
print("\n=== Testing Dashboard ===")
response = requests.get(f"{BASE_URL}/dashboard/{test_user}")
if response.status_code == 200:
    data = response.json()
    print(f"Total Attempted: {data['total_attempted']}")
    print(f"Total Solved: {data['total_solved']}")
    print(f"Success Rate: {data['success_rate']}%")
    print(f"Total Submissions: {data['total_submissions']}")
    print(f"\nBy Category:")
    for cat, stats in data['by_category'].items():
        print(f"  {cat}: {stats['solved']}/{stats['attempted']} ({stats['success_rate']:.1f}%)")
    print(f"\nBy Difficulty:")
    for diff, stats in data['by_difficulty'].items():
        print(f"  {diff}: {stats['solved']}/{stats['attempted']} ({stats['success_rate']:.1f}%)")
    print(f"\nRecent Activity ({len(data['recent_activity'])} items):")
    for activity in data['recent_activity'][:3]:
        print(f"  - {activity['problem_title']}: {'✓' if activity['is_correct'] else '✗'}")
else:
    print(f"Error: {response.status_code} - {response.text}")

# Test 3: Get submission history
print("\n=== Testing Submission History ===")
response = requests.get(f"{BASE_URL}/dashboard/{test_user}/submissions")
if response.status_code == 200:
    submissions = response.json()
    print(f"Total submissions found: {len(submissions)}")
    for sub in submissions[:3]:
        print(f"  Problem {sub['problem_id']}: {'✓' if sub['is_correct'] else '✗'} - {sub['submitted_answer']}")
else:
    print(f"Error: {response.status_code} - {response.text}")
