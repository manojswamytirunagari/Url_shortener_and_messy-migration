URL Shortener API

This project is a simple URL Shortener built using Flask. It allows users to generate short codes for long URLs, redirect using those short codes, and retrieve usage statistics for each short URL.

Project Structure:
- Flask backend (`app/main.py`)
- Unit tests (`tests/test_basic.py`)
- In-memory storage using Python dictionaries
- URL validation and short code generation handled in utility functions

Main Features:
- POST /shorten: Accepts a long URL and returns a short code
- GET /<code>: Redirects to the original URL using the short code
- GET /stats/<code>: Returns the number of times the short URL was used and when it was created
- GET /api/health: Returns service health status

How to Run:
1. Create a virtual environment and activate it:
   python -m venv venv
   venv\Scripts\activate  (Windows)

2. Install dependencies:
   pip install -r requirements.txt

3. Start the Flask server:
   python app/main.py

4. Open http://localhost:5000 or use tools like Postman to test API endpoints.

How to Run Tests:
1. Make sure your virtual environment is activated
2. Run the tests using:
   $env:PYTHONPATH = "."
   pytest

Test Status:
All test cases passed (6 total):
- Health check
- URL shortening
- Redirection
- Stats tracking

Python version: 3.13.5
Framework: Flask 2.3.2
Testing: Pytest 7.4.0

This project does not use a database. All data is stored in-memory using Python dictionaries.
