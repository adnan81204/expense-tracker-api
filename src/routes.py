from flask import Blueprint, jsonify, request

from storage import load_expenses, save_expenses
from utils import validate_expense

expense_routes = Blueprint("expense_routes", __name__)


@expense_routes.route("/")
def home():
    return jsonify({
        "message": "Welcome to Smart Expense Tracker API"
    })


# -----------------------------
# Add Expense
# -----------------------------
@expense_routes.route("/expenses", methods=["POST"])
def add_expense():
    data = request.get_json()

    valid, message = validate_expense(data)

    if not valid:
        return jsonify({"error": message}), 400

    expenses = load_expenses()

    new_id = max([expense["id"] for expense in expenses], default=0) + 1

    new_expense = {
        "id": len(expenses) + 1,
        "title": data["title"],
        "amount": data["amount"],
        "category": data["category"],
        "date": data["date"]
    }

    expenses.append(new_expense)

    save_expenses(expenses)

    return jsonify(new_expense), 201


# -----------------------------
# View All Expenses
# -----------------------------
@expense_routes.route("/expenses", methods=["GET"])
def get_expenses():
    expenses = load_expenses()
    return jsonify(expenses), 200


# -----------------------------
# Filter by Category
# -----------------------------
@expense_routes.route("/expenses/category/<string:category>", methods=["GET"])
def filter_by_category(category):
    expenses = load_expenses()

    filtered = [
        expense
        for expense in expenses
        if expense["category"].lower() == category.lower()
    ]

    return jsonify(filtered), 200


# -----------------------------
# Total Expenses
# -----------------------------
@expense_routes.route("/expenses/summary", methods=["GET"])
def expense_summary():
    expenses = load_expenses()

    total = sum(expense["amount"] for expense in expenses)

    category_total = {}

    for expense in expenses:
        category = expense["category"]

        category_total[category] = (
            category_total.get(category, 0)
            + expense["amount"]
        )

    return jsonify({
        "total_expense": total,
        "category_summary": category_total
    })


# -----------------------------
# Delete Expense
# -----------------------------
@expense_routes.route("/expenses/<int:expense_id>", methods=["DELETE"])
def delete_expense(expense_id):
    expenses = load_expenses()

    updated = [
        expense
        for expense in expenses
        if expense["id"] != expense_id
    ]

    if len(updated) == len(expenses):
        return jsonify({
            "error": "Expense not found"
        }), 404

    save_expenses(updated)

    return jsonify({
        "message": "Expense deleted successfully"
    })