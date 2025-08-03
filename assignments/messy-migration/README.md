User Management API

This is a refactored version of a user management application built with Flask. It allows you to create users, view the list of users, search for users by name, and log in. The backend uses SQLite for storing user data and includes sample data to help you get started. The project also includes automated tests using pytest.

How to Set Up and Run the Project

1. First, clone this project folder to your computer.

2. Create a virtual environment using the following command
python -m venv venv

3. Activate the virtual environment
For Windows users, run
venv\Scripts\activate

4. Install the required Python packages
pip install -r requirements.txt

5. Initialize the database with sample data
python init_db.py

6. Start the Flask application
flask run

The application will start running on http://127.0.0.1:5000

To run the test cases and check if everything is working correctly
pytest

API Routes Overview

GET /users
Returns the list of all users

POST /users
Adds a new user

GET /search
Searches for users based on their name

POST /login
Simulates user login based on email and password

Folder Structure

app folder contains the main application code including routes, models, and utility functions

tests folder contains the test cases for the application

init_db.py is the file used to set up the database with sample user data

main.py is the entry point for running the Flask application

requirements.txt contains the list of required Python packages

README.md is the file you are currently reading

Tools and Technologies Used

Python with Flask framework

SQLite database

pytest for testing

About the Project

This project is part of a coding challenge that required cleaning up and restructuring a messy legacy codebase. The focus was on improving code structure, maintaining test coverage, and making the application easier to understand and maintain. All tests are passing and the application is now easier to use and develop further.
