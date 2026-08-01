from flask import Flask
from routes import expense_routes

app = Flask(__name__)

app.register_blueprint(expense_routes)

if __name__ == "__main__":
    app.run(debug=True)