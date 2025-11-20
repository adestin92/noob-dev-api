import requests
import json

# Fetch OpenAPI spec from running server
response = requests.get('http://127.0.0.1:8000/openapi.json')
data = response.json()

# Save to file
with open('docs/openapi.json', 'w') as f:
    json.dump(data, f, indent=2)

print('Generated docs/openapi.json')
