# 🧾 Flask User Registration System (SQLite + SQLAlchemy)

A beginner-friendly Flask project that allows users to register by entering their **First Name**, **Last Name**, and selecting a **Role** from a dropdown list.  
All registered users are stored inside a **SQLite database** using **Flask-SQLAlchemy ORM**.

This project is a great starting point for learning how Flask works with HTML forms and databases.

---

## ✨ What This Project Does

This project contains a simple registration form where a user can:

✅ Enter First Name  
✅ Enter Last Name  
✅ Select a Role (SDE, Tester, Data Analyst, etc.)  
✅ Submit the form  
✅ Save the data into SQLite database  

The database table is created automatically when you run the project.

---

## 🚀 Features

- 📌 Simple Flask routing
- 📝 HTML registration form
- 🎨 Clean UI using CSS
- 📥 Form data sent using POST method
- 🗃️ Data stored in SQLite database
- 🧠 SQLAlchemy ORM Model for database table
- 🏗️ Table auto-created using `db.create_all()`

---

## 🛠️ Tech Stack Used

| Technology | Purpose |
|----------|---------|
| Python | Backend programming |
| Flask | Web framework |
| Flask-SQLAlchemy | ORM (Database handling) |
| SQLite | Database |
| HTML | Frontend form |
| CSS | Styling |

---

## 📂 Project Folder Structure

Recommended structure:

FlaskUserRegistration/
│
├── app.py
├── README.md
├── requirements.txt
├── .gitignore
│
├── templates/
│ ├── index.html
│ └── view_users.html (optional)
│
└── static/ (optional for css/images)


---

## ⚙️ Setup Instructions

Follow these steps to run this project on your system.

---

### ✅ 1. Clone the Repository

```bash
git clone https://github.com/your-username/your-repo-name.git
✅ 2. Go into the project folder
cd your-repo-name
✅ 3. Create a Virtual Environment (Recommended)
python -m venv venv
✅ 4. Activate the Virtual Environment
Windows:
venv\Scripts\activate
Mac/Linux:
source venv/bin/activate
✅ 5. Install Required Libraries
pip install flask flask-sqlalchemy
✅ 6. Run the Flask App
python app.py
✅ 7. Open in Browser
Once Flask starts, open:

http://127.0.0.1:5000/
🗄️ Database Information
This project uses SQLite, which creates a .db file automatically.

Example database file name:

registration.db
The database table is created using:

with app.app_context():
    db.create_all()
🧱 SQLAlchemy Model Used
The model used in this project:

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    f_name = db.Column(db.String(200), nullable=False)
    s_name = db.Column(db.String(200), nullable=False)
    role = db.Column(db.String(200))

This creates a table with:

id (auto generated)
f_name
s_name
email
role

📌 HTML Form Details

The registration form contains:
First Name input
Last Name input
Email input
Role dropdown
Submit button

The form sends data using:

<form method="POST" action="/register">
🧪 Example Roles Available
SDE
TESTER
AI ENGINEER
DATA ANALYST
DATA SCIENCE
BUSINESS ANALYST

💡 Common Errors & Fixes
❌ 1. "no such table" error
This happens if you did not create the table.

✅ Fix:
Make sure you have:

with app.app_context():
    db.create_all()
❌ 2. Role not coming in Flask
This happens if you forget name="role" in <select>.

✅ Fix:

<select name="role">
❌ 3. Jinja variable not defined
This happens when you use variables in HTML but don’t send them from Flask.

✅ Fix:
Always pass required variables or use:

{% if variable is defined %}
📌 Recommended .gitignore
You should not upload your virtual environment or database file.

Create .gitignore file and add:

venv/
__pycache__/
*.pyc
*.db
.idea/
.vscode/
📦 requirements.txt
Generate requirements file:

pip freeze > requirements.txt
Install dependencies using:

pip install -r requirements.txt
🌟 Future Improvements (Ideas)
This project can be improved further by adding:

✅ Display users in a separate page

🗑️ Delete user feature
✏️ Update/Edit user feature
🔐 Login system
⚠️ Flash messages (success/error)
🎨 Bootstrap design
🧾 Form validations

👨‍💻 Author
Made with ❤️ using Flask.

Author: Praveen Kumar
College Project / Flask Practice Project