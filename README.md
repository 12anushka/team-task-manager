# 🚀 Team Task Manager

A full-stack web application to manage projects, assign tasks, and track progress with role-based access control (Admin/Member).

---

## 🔥 Features

* 🔐 User Authentication (Signup/Login)
* 👥 Role-Based Access (Admin / Member)
* 📁 Project Management
* ✅ Task Creation & Assignment
* 📊 Dashboard (Total, Completed, Pending, Overdue Tasks)
* 🌐 REST API with Flask
* 💾 SQLite Database

---

## 🛠️ Tech Stack

* **Frontend:** HTML, CSS, JavaScript, Bootstrap
* **Backend:** Flask (Python)
* **Database:** SQLite
* **Deployment:** Railway

---

## 📂 Project Structure

```
team-task-manager/
│
├── backend/
│   ├── app.py
│   ├── models.py
│   ├── routes.py
│   ├── auth.py
│   └── extensions.py
│
├── frontend/
│   ├── index.html
│   ├── login.html
│   ├── signup.html
│   ├── dashboard.html
│   └── js/
│       └── app.js
│
├── requirements.txt
├── Procfile
└── README.md
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone Repository

```
git clone https://github.com/12anushka/team-task-manager.git
cd team-task-manager
```

### 2️⃣ Install Dependencies

```
pip install -r requirements.txt
```

### 3️⃣ Run Backend

```
cd backend
python app.py
```

### 4️⃣ Run Frontend

Open:

```
frontend/index.html
```

(or use Live Server)

---

## 🌐 API Endpoints

| Method | Endpoint                 | Description    |
| ------ | ------------------------ | -------------- |
| POST   | /auth/signup             | Register user  |
| POST   | /auth/login              | Login user     |
| GET    | /api/dashboard/<user_id> | Get user tasks |

---

## 🚀 Deployment

Deployed using Railway.

Backend URL:

```
https://your-app-name.up.railway.app
```

---

## ⚠️ Notes

* SQLite database resets on redeploy (Railway limitation)
* For production, PostgreSQL is recommended

---

## 👩‍💻 Author

**Anushka Lodhi**
GitHub: https://github.com/12anushka

---

## ⭐ Future Improvements

* JWT Authentication
* User dropdown instead of manual ID
* Charts dashboard
* Dark mode UI
* PostgreSQL integration

---
