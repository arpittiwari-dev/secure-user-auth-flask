from flask import Flask, render_template, request
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "mysql+pymysql://root:@localhost/user_authentication"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

# User model
class User(db.Model):
    __tablename__ = "login"

    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)

@app.route("/", methods=["GET", "POST"])
def login():
    message = None

    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        user = User.query.filter_by(email=email).first()

        if user and check_password_hash(user.password, password):
            message = "Login successful ✅"
        else:
            message = "Invalid email or password ❌"

    return render_template("login.html", message=message)

if __name__ == "__main__":
    with app.app_context():
        db.create_all()

        # Create a test user ONLY ONCE
        if not User.query.filter_by(email="test@gmail.com").first():
            user = User(
                email="test@gmail.com",
                password=generate_password_hash("1234")
            )
            db.session.add(user)
            db.session.commit()

    app.run(debug=True)
