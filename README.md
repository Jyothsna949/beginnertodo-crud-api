# Beginner Todo CRUD API

This project implements CRUD operations using Django REST Framework.

## Features
- Create Todo
- List Todos
- Update Todo
- Delete Todo

## Tech Stack
- Python
- Django
- Django REST Framework

## How to Run
1. pip install -r requirements.txt
2. python manage.py migrate
3. python manage.py runserver

## API Endpoints

| Method | Endpoint | Description |
|------|---------|-------------|
| POST | /todos/ | Create a new todo |
| GET | /todos/ | List all todos |
| GET | /todos/{id}/ | Retrieve a single todo |
| PUT | /todos/{id}/ | Update a todo |
| DELETE | /todos/{id}/ | Delete a todo |


