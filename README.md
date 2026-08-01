# Smart Expense Tracker API

A REST API built using Flask to manage personal expenses.

## Features

- Add an expense
- View all expenses
- Filter expenses by category
- Calculate total expenses
- Delete an expense

## Project Structure

```
expense-tracker-api/
│
├── README.md
├── AI_NOTES.md
├── requirements.txt
├── src/
│   ├── app.py
│   ├── routes.py
│   ├── storage.py
│   ├── utils.py
│   └── expenses.json
└── tests/
    └── test_api.py
```

## Installation

```bash
pip install -r requirements.txt
```

## Run the Server

```bash
python src/app.py
```

Server:

```
http://127.0.0.1:5000
```

## Run the Tests

```bash
pytest
```

## API Endpoints

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | / | Welcome endpoint |
| POST | /expenses | Add a new expense |
| GET | /expenses | View all expenses |
| GET | /expenses/category/<category> | Filter expenses by category |
| GET | /expenses/summary | Calculate total expenses |
| DELETE | /expenses/<id> | Delete an expense |