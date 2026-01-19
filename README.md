# Secure User Authentication System (Python Flask)

A simple and secure user authentication system built with Python Flask, SQLAlchemy, and MySQL. This application provides a login interface where users can authenticate using their email and password. Passwords are securely hashed using Werkzeug's security functions.

## Features

- User registration and login functionality
- Secure password hashing with Werkzeug
- MySQL database integration using SQLAlchemy
- Responsive web interface with custom CSS styling
- Automatic creation of a test user on first run
- Error handling for invalid credentials

## Prerequisites

Before running this application, ensure you have the following installed:

- Python 3.7 or higher
- MySQL Server
- pip (Python package manager)

## Installation

1. **Clone the repository:**
   ```
   git clone <repository-url>
   cd "Secure User Authentication System (Python Flask)"
   ```

2. **Install dependencies:**
   ```
   pip install flask flask-sqlalchemy pymysql werkzeug
   ```

3. **Set up MySQL database:**
   - Create a MySQL database named `user_authentication`
   - Update the database URI in `app.py` if necessary:
     ```python
     app.config["SQLALCHEMY_DATABASE_URI"] = "mysql+pymysql://username:password@localhost/user_authentication"
     ```
     Replace `username` and `password` with your MySQL credentials.

4. **Run the application:**
   ```
   python app.py
   ```

   The application will start in debug mode and be accessible at `http://localhost:5000`.

## Usage

1. Open your web browser and navigate to `http://localhost:5000`.
2. Use the test credentials to log in:
   - Email: `test@gmail.com`
   - Password: `1234`
3. Upon successful login, you'll see a success message. Invalid credentials will display an error message.

## Project Structure

```
Secure User Authentication System (Python Flask)/
├── .gitignore             # Git ignore file for excluding unnecessary files
├── app.py                 # Main Flask application
├── static/
│   └── style.css          # CSS styles for the login page
├── templates/
│   └── login.html         # HTML template for the login form
└── README.md              # This file
```

## Database Schema

The application uses a single `login` table with the following columns:

- `id`: Primary key (Integer)
- `email`: User's email address (String, unique)
- `password`: Hashed password (String)

## Security Notes

- Passwords are hashed using `werkzeug.security.generate_password_hash` before storage.
- Password verification is done using `werkzeug.security.check_password_hash`.
- The application uses SQLAlchemy's ORM for secure database interactions.
- In a production environment, consider additional security measures such as HTTPS, rate limiting, and input validation.

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- Flask documentation
- SQLAlchemy documentation
- Werkzeug security utilities
