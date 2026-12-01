# SocialConnect – Social Media Platform

A modern, full‑stack social media web application built with **React** and **FastAPI**. Pulse enables users to connect, share posts, follow other users, exchange messages, and explore trending content in a clean, minimalistic interface.

---

## 📸 Screenshots

<img width="975" height="503" alt="image" src="https://github.com/user-attachments/assets/c1d242a7-6a33-4800-91d0-1574cfc85967" />
<img width="975" height="508" alt="image" src="https://github.com/user-attachments/assets/30685860-7465-4664-96b1-5761c3211d95" />
<img width="975" height="1018" alt="image" src="https://github.com/user-attachments/assets/90fbe6e9-4882-403c-a2fb-c5157e894a57" />
<img width="975" height="1018" alt="image" src="https://github.com/user-attachments/assets/3bc299b8-1bcf-4741-afd2-2375003b49ae" />
<img width="975" height="548" alt="image" src="https://github.com/user-attachments/assets/254380bd-03c5-4d17-9eb2-d9b08c40ea76" />

---

## 📑 Table of Contents

* Project Overview
* Core Purpose
* Key Features
* Tech Stack
* Architecture Overview
* Project Structure
* Setup & Installation
* Environment Variables
* Running the Application
* Key Functional Workflows
* API Documentation
* Known Challenges & Solutions
* Contributing

---

## 🚀 Project Overview

Pulse is a social media platform designed to provide users with a streamlined experience for sharing content and connecting with others. The application prioritizes simplicity, performance, and a clean user interface while delivering all essential social networking features.

---

## 🎯 Core Purpose

Pulse addresses the need for a lightweight, modern social networking platform that:

* Provides real‑time social interactions without unnecessary complexity
* Offers a distraction‑free, minimalistic UI
* Maintains persistent and synchronized user data
* Delivers responsive performance on modern browsers

---

## ✨ Key Features

### 🔐 Authentication

* User registration with email validation
* Secure login using JWT authentication
* Persistent sessions across refreshes
* Automatic token handling

### 📝 Post Management

* Create text posts with optional images
* Supported formats: JPG, PNG, GIF, WebP
* Hashtag support
* Like, comment, save, and delete posts

### 👥 Follow System

* Follow / unfollow users
* Real‑time follower counts
* User suggestions based on activity

### 💬 Messaging

* Direct user‑to‑user messaging
* Persistent chat history
* Unread message indicators

### 👤 User Profiles

* Editable bio and profile details
* Profile‑based post history
* Followers / following statistics

### 🔍 Explore & Discovery

* Search users and content
* Trending hashtags
* Explore feed

### 🔖 Saved Posts

* Bookmark posts
* Persistent saved collection

### 🔔 Notifications

* Activity‑based notifications
* Mark as read functionality

---

## 🛠 Tech Stack

### Frontend

* **React 18** – UI framework
* **Vite** – Build tool
* **React Router DOM** – Routing
* **Axios** – API communication
* **Tailwind CSS** – Styling
* **Lucide React** – Icons

### Backend

* **FastAPI** – REST API framework
* **SQLAlchemy** – ORM
* **PostgreSQL** – Database
* **Pydantic** – Data validation
* **Python‑Jose** – JWT handling
* **Passlib (BCrypt)** – Password hashing
* **Uvicorn** – ASGI server

---

## 🧱 Architecture Overview

Pulse follows a **client‑server architecture** with clear separation of concerns.

```
React Frontend  <-->  FastAPI Backend  <-->  PostgreSQL Database
```

### Communication Flow

* REST APIs over HTTP
* JWT‑based authentication
* Database as single source of truth

---

## 📂 Project Structure

```
pulse/
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── services/
│   │   ├── App.jsx
│   │   └── main.jsx
│   └── vite.config.js
│
├── backend/
│   ├── app/
│   │   ├── models/
│   │   ├── routers/
│   │   ├── schemas/
│   │   ├── utils/
│   │   └── main.py
│   ├── requirements.txt
│   └── .env
│
└── README.md
```

---

## ⚙️ Setup & Installation

### Prerequisites

* Node.js 18+
* Python 3.11+
* PostgreSQL 14+
* Git

### Clone Repository

```bash
git clone https://github.com/yourusername/pulse.git
cd pulse
```

### Backend Setup

```bash
cd backend
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate # macOS/Linux
pip install -r requirements.txt
```

### Frontend Setup

```bash
cd frontend
npm install
```

---

## 🔐 Environment Variables

Create a `.env` file in `backend/`:

```
DATABASE_URL=postgresql://username:password@localhost:5432/pulse_db
SECRET_KEY=your-secret-key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=1440
CORS_ORIGINS=http://localhost:5173
DEBUG=True
```

---

## ▶️ Running the Application

### Backend

```bash
uvicorn app.main:app --reload
```

API available at: `http://localhost:8000`

Swagger Docs: `http://localhost:8000/docs`

### Frontend

```bash
npm run dev
```

Frontend available at: `http://localhost:5173`

---

## 🔄 Key Functional Workflows

* User authentication with JWT
* Post creation with image uploads
* Follow / unfollow synchronization
* Real‑time messaging
* Profile updates

---

## 📘 API Documentation

Available via **Swagger UI** at `/docs` when backend is running.

---

## 🧩 Known Challenges & Solutions

**Data loss on refresh** → Solved by server‑side fetching on component mount

**Follow UI not updating** → Added refresh callbacks

**401 errors** → Implemented Axios interceptors

**Image upload issues** → Added multipart upload endpoint

**Response inconsistency** → Standardized API formats

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Commit changes
4. Push and open a Pull Request

### Code Standards

* React best practices
* PEP‑8 for Python
* Conventional commit messages

---

⭐ *Pulse is built for learning, scalability, and clean architecture.*
