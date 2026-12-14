# fullstack_developer_capstone: Dealerships Review & Car Management Web Application

**Project Name**: `fullstack_developer_capstone`  
**Repository Name**: `xrwvm-fullstack_developer_capstone`

A full-stack web application designed for a national car dealership network. The platform allows visitors to explore dealerships across the United States, browse car makes and models, read customer reviews enriched with sentiment analysis, and submit their own dealer reviews.

This project is developed as the capstone for the **IBM Full Stack Software Developer Professional Certificate**.

---

## Architecture Overview

The system utilizes a modern microservices and hybrid-database architecture:

```
+-------------------------------------------------------------+
|                     Client Browser                          |
|             (React.js SPA + Static HTML Pages)              |
+-------------------------------------------------------------+
                               |
                               v
+-------------------------------------------------------------+
|                     Django Web Server                       |
|           (Authentication, ORM, REST API Proxy)             |
+-------------------------------------------------------------+
           |                                  |
           v                                  v
+----------------------+           +----------------------+
|  Node.js / Express   |           |    Flask Sentiment   |
|   Database Microsvc  |           |      Microservice    |
+----------------------+           +----------------------+
           |                                  |
           v                                  v
+----------------------+           +----------------------+
|   MongoDB Database   |           |   NLTK VADER Engine  |
| (Dealerships/Reviews)|           +----------------------+
+----------------------+
```

### Core Components
1. **Frontend**:
   - **Static Pages**: Responsive HTML5, Bootstrap 5, and custom CSS for `Home`, `About Us`, and `Contact Us` pages.
   - **React.js Application**: Dynamic Single Page Application (SPA) providing user registration, dealership search by state, dealer details, review listings with sentiment indicators, and review submission.
2. **Django Backend**:
   - User authentication and session management (Sign up, Log in, Log out).
   - Relational data model for **Car Makes** and **Car Models** using SQLite.
   - Django Admin site with registered models and custom inline administration.
   - Proxy endpoints forwarding client requests to microservices.
3. **Node.js & Express Database Microservice**:
   - RESTful API interacting with **MongoDB** via Mongoose.
   - Manages dealerships and customer reviews collections with filtering and search endpoints.
4. **Flask Sentiment Analyzer Microservice**:
   - Natural Language Processing (NLP) service powered by **NLTK VADER (Valence Aware Dictionary and sEntiment Reasoner)**.
   - Analyzes customer review text and classifies sentiment into `positive`, `neutral`, or `negative`.
5. **CI/CD & Cloud Deployment**:
   - Automated testing and linting (`flake8`, `jshint`) via **GitHub Actions**.
   - Production container/service orchestration and deployment on **Railway**.

---

## Directory Structure

```
├── .github/workflows/       # GitHub Actions CI/CD workflows
├── server/
│   ├── database/            # Node.js + Express + MongoDB microservice
│   │   ├── data/            # Seed data (dealerships.json, reviews.json)
│   │   ├── app.js           # Express endpoints & Mongoose connection
│   │   └── package.json
│   ├── djangoapp/           # Django application
│   │   ├── microservices/   # Flask NLTK sentiment analysis microservice
│   │   ├── models.py        # CarMake & CarModel ORM models
│   │   ├── views.py         # Auth, car inventory & proxy views
│   │   ├── restapis.py      # Microservice client helpers
│   │   └── urls.py          # Application route definitions
│   ├── djangoproj/          # Django project settings & configuration
│   ├── frontend/            # React.js frontend source & build assets
│   │   ├── src/             # React components (Dealers, Dealer, PostReview, Register)
│   │   └── static/          # Static HTML pages (About.html, Contact.html)
│   ├── requirements.txt     # Python backend dependencies
│   └── manage.py
└── README.md
```

---

## Local Development Setup

### Prerequisites
- Python 3.9+
- Node.js (v18+) and npm
- MongoDB Community Server
- Railway CLI (for production deployment)

### 1. MongoDB & Express Microservice
```bash
# Start MongoDB locally (or via brew services)
brew services start mongodb-community

# Start Express Database Microservice
cd server/database
npm install
node app.js  # Runs on port 3030
```

### 2. Flask Sentiment Analyzer Microservice
```bash
cd server/djangoapp/microservices
pip install -r requirements.txt
python -m nltk.downloader vader_lexicon
python app.py  # Runs on port 5050
```

### 3. Frontend React Build
```bash
cd server/frontend
npm install
npm run build
```

### 4. Django Server
```bash
cd server
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

python manage.py makemigrations
python manage.py migrate
python manage.py runserver  # Runs on port 8000
```

Visit `http://localhost:8000` to access the application.

---

## License & Attribution

This project was built as part of the IBM Full Stack Software Developer Capstone course curriculum.
