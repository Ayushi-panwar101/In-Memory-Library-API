# In-Memory Library API

## Project Title & Goal

In-Memory Library API – A RESTful API built using FastAPI to manage a library’s book inventory using in-memory storage without any database.

## Setup Instructions

### Prerequisites

- Python 3.9 or above
- pip installed

### Steps to Run the Project

```bash
# Clone the repository
git clone https://github.com/<your-username>/in-memory-library-api.git

# Move into the project folder
cd in-memory-library-api

# (Optional but recommended) Create virtual environment
python -m venv venv
venv\Scripts\activate   # Windows
source venv/bin/activate  # Mac/Linux

# Install dependencies
pip install fastapi uvicorn

# Run the application
uvicorn main:app --reload
```

### Access the API

- Swagger UI: http://127.0.0.1:8000/docs

## The Logic (How I Thought)

### Why did I choose this approach?

I chose FastAPI because it is lightweight, easy to set up, and automatically provides Swagger UI for testing REST endpoints. Since the requirement was to use strictly in-memory storage, I used a Python dictionary to store book data during runtime without using any database.

### What was the hardest bug I faced, and how did I fix it?

The hardest bug was a route conflict where `/books/search` was being interpreted as `/books/{id}`. This caused a 422 error. I fixed it by defining the static route (`/books/search`) before the dynamic route (`/books/{id}`), ensuring FastAPI matched routes correctly.

Another issue was a JSON decoding error caused by sending multiple book objects in a single POST request. I resolved this by sending one book object per request, as expected by the API.

## Output Screenshots

### Get books by Id (Get /books/{id})

![Get Book By Id](Screenshots/Get_book_id_2.png)

### Search Books by Year (GET /books/search?year=2024)

![Search Books 2024-1](Screenshots/Search_books_2024_1.png)
![Search Books 2024-2](Screenshots/Search_books_2024_2.png)

These screenshots confirm that the API endpoints work as expected and return correct responses.

## Future Improvements

If I had two more days, I would:

- Add persistent storage using a database like SQLite or PostgreSQL
- Implement update (PUT) functionality for books
- Add pagination and filtering by author or title
- Add authentication and input validation enhancements
- Write automated unit tests using pytest
