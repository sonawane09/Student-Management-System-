# Student Management System

A beginner-friendly Student Management System using **Python (Flask), HTML, CSS and MySQL**.

## Features
- Add student records
- View all students
- Search by name, email or course
- Update student details
- Delete student records
- Responsive layout for mobile screens

## 1. Requirements
- Python 3.10 or newer
- MySQL Server and MySQL Workbench (Workbench is optional)
- Git (optional, for uploading to GitHub)

## 2. Create the database
1. Start MySQL Server.
2. Open MySQL Workbench or the MySQL command line.
3. Open `schema.sql` and run the complete script.
4. It creates the `student_db` database and `students` table.

## 3. Install and run on Windows
Open Command Prompt inside this project folder:

```bash
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Set your database password (replace the example with your actual MySQL root password):

```cmd
set DB_HOST=localhost
set DB_USER=root
set DB_PASSWORD=your_mysql_password
set DB_NAME=student_db
```

Start the website:

```bash
py app.py
```

Open `http://127.0.0.1:5000` in your browser.

## 4. Upload to GitHub
GitHub stores your code; it does not automatically run Flask or host your MySQL database.

1. Sign in at https://github.com
2. Select **New repository** and name it `student-management-system`.
3. Keep it Public if you want others to view the code. Do not upload passwords.
4. Upload the project files/folders, or use Git:

```bash
git init
git add .
git commit -m "Student Management System project"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/student-management-system.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username.

## 5. Important: making it a live website
To make the website accessible to everyone through a public URL, deploy the Flask app to a Python hosting service and use a separately hosted MySQL database. Configure `DB_HOST`, `DB_USER`, `DB_PASSWORD`, `DB_NAME` and `SECRET_KEY` in the hosting service's environment variables. Never publish database credentials in GitHub.

## 6. Using MySQL from an Android phone
MySQL Server is a database service, not just an app. A phone app can connect to a MySQL server, but it does not necessarily run the full server on the phone. For a beginner, keep MySQL Server on your computer and use a MySQL client app on Android to connect to that server over a secure network/VPN. Do not expose port 3306 publicly. You can also use a cloud-hosted MySQL database and connect to it from a phone client.

## Troubleshooting
- `Access denied`: check `DB_USER` and `DB_PASSWORD`.
- `Unknown database`: run `schema.sql` first.
- `Can't connect to MySQL server`: make sure the MySQL service is running and host/port are correct.
- `ModuleNotFoundError`: activate your virtual environment and run `pip install -r requirements.txt`.
