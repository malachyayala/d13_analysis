#!/usr/bin/env python3
import requests

# FEC API endpoint
base_url = "https://api.open.fec.gov/v1"
api_key = "a49EtS89N0HaE7kJApdAjMu5MT9fEe4ydPbKNeui"

# You're making TWO different requests. Choose one:

# Option 1: Search for candidates by name
candidate_endpoint = f"{base_url}/candidates/search/"
params = {
    "q": "espaillat",  # Since you're looking for NY-13 (Adriano Espaillat)
    "state": "NY",
    "api_key": api_key
}
response = requests.get(candidate_endpoint, params=params)

# Option 2: Get ALL candidates for NY-13
params = {
    "state": "NY",
    "district": "13",
    "api_key": api_key,
    "cycle": 2024,  
    "is_active_candidate": True
}
response = requests.get(f"{base_url}/candidates/", params=params)  # Remove the 'search' part

# Process the response
data = response.json()

# Check results
if 'results' in data and data['results']:
    print(f"Found {len(data['results'])} candidates\n")
    for candidate in data['results']:
        print(f"Name: {candidate['name']}")
        print(f"Candidate ID: {candidate['candidate_id']}")
        print(f"Party: {candidate['party_full']}")  # 'party_full' gives full name
        print(f"State/District: {candidate['state']}-{candidate['district']}")
        print("---")
else:
    print("No results found")
    print(f"API Response: {data}")  # Debug info