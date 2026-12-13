# Tea_Menu API ☕

A simple read-only REST API built using **FastAPI** to manage and display tea, snacks, and combo menu items.

## Features

- Get all menu items
- Filter menu by category (chai, snacks, combos)
- Get a menu item by ID
- Pydantic response validation
- HTTP error handling
- Interactive API documentation

## Tech Stack

- Python
- FastAPI
- Pydantic
- Uvicorn

## Project Structure

```text
tea_menu/
├── main.py
├── models.py
├── data.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

```bash
git clone <YOUR_REPOSITORY_URL>
cd tea_menu

python3 -m venv venv
source venv/bin/activate

pip install -r requirements.txt
```

## Run the Application

```bash
uvicorn main:app --reload
```

## API Documentation

Once the server is running, visit:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome message |
| GET | `/menu` | Get all menu items |
| GET | `/menu?category=chai` | Filter by category |
| GET | `/menu/{item_id}` | Get menu item by ID |

## Author

**Puneet Sharma**

Built with ❤️ using FastAPI.
