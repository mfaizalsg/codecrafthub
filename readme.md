# 🚀 CodeCraftHub

A simple and beginner-friendly REST API project built using **Python Flask** that helps developers track courses they want to learn.

This project is designed to teach you the fundamentals of:

* REST APIs
* CRUD operations
* JSON-based data storage (no database required)

---

# 📌 Project Overview

**CodeCraftHub** allows you to:

* Add courses you want to learn
* Track progress (Not Started → In Progress → Completed)
* Set target completion dates
* Manage everything via REST APIs

👉 Perfect for beginners learning backend development with Flask.

---

# ✨ Features

* ✅ Create, Read, Update, Delete (CRUD) operations
* ✅ JSON file storage (no database needed)
* ✅ Auto-generated course IDs
* ✅ Input validation (status, date format)
* ✅ Error handling for common issues
* ✅ Beginner-friendly structure

---

# 🛠️ Installation Guide (Step-by-Step)

## 1. Install Python

Make sure Python is installed:

```bash
python --version
```

If not, download from: https://www.python.org/

---

## 2. Create Project Folder

```bash
mkdir CodeCraftHub
cd CodeCraftHub
```

---

## 3. Create Virtual Environment (Recommended)

```bash
python -m venv venv
```

Activate it:

**Windows:**

```bash
venv\Scripts\activate
```

**Mac/Linux:**

```bash
source venv/bin/activate
```

---

## 4. Install Flask

```bash
pip install flask
```

---

## 5. Add Project Files

Create:

* `app.py` → main Flask app
* `courses.json` → will be auto-created

---

# ▶️ How to Run the Application

```bash
python app.py
```

You should see:

```
Running on http://127.0.0.1:5000/
```

---

# 🌐 API Endpoints

Base URL:

```bash
http://127.0.0.1:5000
```

---

## 📌 1. Create Course

**POST /api/courses**

```bash
curl -X POST http://127.0.0.1:5000/api/courses \
-H "Content-Type: application/json" \
-d '{
  "name": "Flask Basics",
  "description": "Learn Flask",
  "target_date": "2026-04-10",
  "status": "Not Started"
}'
```

---

## 📌 2. Get All Courses

**GET /api/courses**

```bash
curl http://127.0.0.1:5000/api/courses
```

---

## 📌 3. Get Single Course

**GET /api/courses/<id>**

```bash
curl http://127.0.0.1:5000/api/courses/1
```

---

## 📌 4. Update Course

**PUT /api/courses/<id>**

```bash
curl -X PUT http://127.0.0.1:5000/api/courses/1 \
-H "Content-Type: application/json" \
-d '{
  "name": "Flask Advanced",
  "description": "Deep dive",
  "target_date": "2026-05-01",
  "status": "In Progress"
}'
```

---

## 📌 5. Delete Course

**DELETE /api/courses/<id>**

```bash
curl -X DELETE http://127.0.0.1:5000/api/courses/1
```

---

# 🧪 Testing Instructions

You can test APIs using:

### ✅ Option 1: curl (Terminal)

Run the commands shown above

---

### ✅ Option 2: Postman

* Open Postman
* Create a new request
* Select method (GET, POST, etc.)
* Enter URL
* Add JSON body for POST/PUT

---

### ✅ Option 3: VS Code Extension

Use **Thunder Client** for easy API testing

---

# ⚠️ Troubleshooting

## ❌ Flask not found

```bash
ModuleNotFoundError: No module named 'flask'
```

👉 Fix:

```bash
pip install flask
```

---

## ❌ Port already in use

```bash
Address already in use
```

👉 Fix:

* Close other running Flask apps
* Or change port in `app.py`:

```python
app.run(port=5001)
```

---

## ❌ JSON Decode Error

👉 Happens if `courses.json` is corrupted

Fix:

* Delete the file
* Restart app (it will recreate automatically)

---

## ❌ Invalid Date Format

👉 Use only:

```
YYYY-MM-DD
```

---

## ❌ Invalid Status

Allowed values:

* Not Started
* In Progress
* Completed

---

# 📁 Project Structure

```
CodeCraftHub/
│
├── app.py           # Main Flask application
├── courses.json     # Data storage (auto-created)
└── README.md        # Project documentation
```

---

# 🧠 What You Learn

* REST API fundamentals
* Flask basics
* CRUD operations
* JSON file handling
* Error handling & validation

---

# 🚀 Future Improvements

* Add frontend UI (HTML + Bootstrap)
* Add filtering (by status)
* Add search functionality
* Use a real database (SQLite / PostgreSQL)
* Add authentication (login system)

---

# 🙌 Final Note

This project is intentionally simple so you can **focus on understanding REST APIs deeply** before moving to advanced backend systems.

Happy coding! 💻🔥
