# FastAPI Data Analysis Demo

## Overview

This project is a simple backend API built with Python using FastAPI and Pandas.
It reads data from a CSV file, processes it, and returns filtered results through an API endpoint.

The goal of this project is to demonstrate basic backend development, data processing, and API design.

---

## Tech Stack

* Python
* FastAPI
* Pandas
* Uvicorn
* Pytest (for testing)

---

## Features

* Load CSV data using Pandas
* Filter data based on a minimum score
* Return results as JSON
* Simple test cases for API validation

---

## Project Structure

```
fastapi-practice/
│
├── main.py          # FastAPI application
├── data.csv         # Sample dataset
├── test_main.py     # API tests
├── requirements.txt # Dependencies
└── README.md
```

---

## Installation

1. Clone the repository

```
git clone <your-repo-url>
cd fastapi-practice
```

2. Create and activate virtual environment

```
python -m venv venv
venv\Scripts\activate  # Windows
```

3. Install dependencies

```
pip install -r requirements.txt
```

---

## Running the Application

Start the server:

```
uvicorn main:app --reload
```

Open in browser:

```
http://127.0.0.1:8000
```

Interactive API docs (Swagger UI):

```
http://127.0.0.1:8000/docs
```

---

## API Endpoint

### GET /analysis/{min_score}

Returns records where score is greater than or equal to `min_score`.

### Example:

```
GET /analysis/80
```

### Response:

```json
[
  {"name": "Yuki", "age": 25, "score": 80},
  {"name": "Anna", "age": 30, "score": 90}
]
```

---

## Testing

Run tests with:

```
pytest
```

### Example test coverage:

* API returns status 200
* Response is a list
* All returned records satisfy the filter condition

---

## What I Learned

* Building APIs using FastAPI
* Processing structured data with Pandas
* Handling JSON responses
* Writing basic API tests using pytest
* Managing Python environments and dependencies

---

## Future Improvements

* Add query parameter support instead of path parameter
* Improve error handling
* Add database integration
* Dockerize the application

---

## Author

Yuki
