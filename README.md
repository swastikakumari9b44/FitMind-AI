# 💪 FitMind AI

### AI-Powered Personalized Fitness & Wellness Platform

FitMind AI is a full-stack fitness platform that combines **personalized workout recommendations, adaptive nutrition planning, health-oriented analytics, and machine-learning-based insights** into a single application.

The platform uses **React** for the frontend, **FastAPI + Python** for backend services, **Firebase** for authentication/data services, and **XGBoost** for machine-learning-based predictions.

> **One platform. Personalized workouts. Smarter nutrition. Data-driven progress.**

---

# 🎯 The Problem

Generic fitness plans often ignore differences in:

* Body composition
* Fitness goals
* Activity levels
* Dietary preferences
* Progress over time
* Individual constraints

FitMind AI aims to provide a more personalized experience by combining user inputs, fitness calculations, recommendation logic, and machine-learning insights.

---

# ✨ Key Features

## 🔐 Authentication

Secure user authentication powered by Firebase.

Users can create an account and access their personalized fitness dashboard.

---

## 🧮 BMI, BMR & TDEE Calculations

FitMind AI calculates commonly used fitness metrics to help personalize recommendations.

### BMI

Provides a body-mass index calculation based on height and weight.

### BMR

Estimates Basal Metabolic Rate.

### TDEE

Estimates Total Daily Energy Expenditure using activity-level information.

These calculations provide inputs for the platform's personalization logic.

---

## 🍎 Adaptive Diet Engine

Generates personalized nutrition recommendations based on user information and fitness goals.

The system can incorporate factors such as:

* Fitness goal
* Activity level
* Estimated calorie requirements
* Dietary preferences
* User profile information

The objective is to provide a more personalized alternative to static diet plans.

---

## 🏋️ Workout Recommendation

Generates workout recommendations based on the user's profile and selected goals.

The platform is designed around the idea of adapting recommendations to the individual rather than providing the same routine to every user.

---

## 🤖 Machine Learning Insights

FitMind AI uses **XGBoost** for machine-learning-based prediction functionality.

The ML component is integrated into the application through the Python backend rather than being isolated as a standalone notebook.

```text id="x1t7rm"
User Data
    ↓
Feature Preparation
    ↓
XGBoost Model
    ↓
Prediction / Insight
    ↓
Frontend Visualization
```

> Model performance and prediction claims should be supported by evaluation results included in the repository.

---

## 📊 Progress Dashboard

The application provides a centralized dashboard for viewing fitness information and progress.

The dashboard brings together:

* Fitness metrics
* Workout information
* Nutrition-related information
* Progress indicators
* Personalized insights

---

## 📈 Weekly Analytics

Visualizes user progress over time using interactive charts.

**Chart.js** is used to transform raw progress data into easier-to-understand visual summaries.

---

## ⏰ Workout Reminders

Provides reminders intended to help users maintain consistency with their workout routine.

---

# 🧠 How FitMind AI Works

```text id="b7h9x2"
                    ┌──────────────────────┐
                    │       User           │
                    │ Profile + Goals      │
                    └──────────┬───────────┘
                               │
              ┌────────────────┼────────────────┐
              │                │                │
              ▼                ▼                ▼
          BMI/BMR/TDEE    Diet Engine     Workout Engine
              │                │                │
              └────────────────┼────────────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │   Python / FastAPI   │
                    │   Backend Services   │
                    └──────────┬───────────┘
                               │
                               ▼
                       ML / XGBoost
                               │
                               ▼
                    Personalized Insights
                               │
                               ▼
                    ┌──────────────────────┐
                    │    React Dashboard   │
                    │ Analytics + Progress │
                    └──────────────────────┘
```

---

# 🏗️ System Architecture

```text id="r3h5vf"
┌────────────────────────────────────────────┐
│                 React Frontend             │
│                                            │
│ Dashboard │ Workouts │ Diet │ Analytics   │
└──────────────────────┬─────────────────────┘
                       │
                       │ REST API
                       ▼
┌────────────────────────────────────────────┐
│              FastAPI Backend               │
│                                            │
│ Recommendation │ Calculations │ ML Logic  │
└───────────┬──────────────────────┬─────────┘
            │                      │
            ▼                      ▼
     ┌──────────────┐       ┌──────────────┐
     │   XGBoost    │       │   Firebase   │
     │  ML Model    │       │ Auth / Data  │
     └──────────────┘       └──────────────┘
```

---

# 🛠️ Tech Stack

| Layer                                 | Technology |
| ------------------------------------- | ---------- |
| **Frontend**                          | React      |
| **Backend**                           | FastAPI    |
| **Language**                          | Python     |
| **Authentication / Backend Services** | Firebase   |
| **Machine Learning**                  | XGBoost    |
| **Data Visualization**                | Chart.js   |
| **API Communication**                 | REST       |

---

# 📸 Product Preview

The application includes multiple user-facing views for authentication, personalization, fitness tracking, and analytics.

### 🏠 Dashboard

![FitMind AI Dashboard](YOUR_SCREENSHOT_1)

### 🏋️ Workout Recommendations

![Workout Recommendations](YOUR_SCREENSHOT_2)

### 🍎 Diet Planning

![Diet Planning](YOUR_SCREENSHOT_3)

### 📊 Weekly Analytics

![Weekly Analytics](YOUR_SCREENSHOT_4)

### 📈 Progress Tracking

![Progress Dashboard](YOUR_SCREENSHOT_5)

> Replace the placeholders above with stable repository-relative image paths. Avoid using temporary GitHub `private-user-images` URLs in the README.

---

# 📁 Project Structure

Update this section to exactly match the repository:

```text id="t8r2qp"
FitMind-AI/
│
├── frontend/
│   ├── src/
│   ├── public/
│   ├── package.json
│   └── ...
│
├── backend/
│   ├── ...
│   ├── requirements.txt
│   └── ...
│
├── models/
│   └── ...
│
├── README.md
└── ...
```

---

# 🚀 Getting Started

## Prerequisites

Make sure you have installed:

* **Node.js**
* **npm**
* **Python 3.9+**
* **Firebase project/configuration**

---

## 1. Clone the Repository

```bash id="m2g6yd"
git clone https://github.com/swastikakumari9b44/FitMind-AI.git
cd FitMind-AI
```

---

# 💻 Frontend Setup

Navigate to the frontend directory:

```bash id="e3n9cb"
cd frontend
```

Install dependencies:

```bash id="c6h4vz"
npm install
```

Start the development server:

```bash id="u5p8fd"
npm run dev
```

Open the local URL provided by Vite in your browser.

---

# ⚙️ Backend Setup

Open a new terminal and navigate to the backend:

```bash id="p4q1zk"
cd backend
```

Create a virtual environment:

```bash id="w7r2cm"
python -m venv venv
```

Activate it.

### Windows

```bash id="y9f3ta"
venv\Scripts\activate
```

### macOS / Linux

```bash id="k2v8bx"
source venv/bin/activate
```

Install dependencies:

```bash id="j6p1rd"
pip install -r requirements.txt
```

Start the FastAPI server:

```bash id="n8q4we"
uvicorn main:app --reload
```

> Update `main:app` if your actual FastAPI entry point uses a different filename or application variable.

---

# 🔑 Environment Variables

Do **not** commit Firebase credentials, API keys, service-account files, or other secrets to GitHub.

Create a local `.env` file containing the required configuration.

Example:

```env id="f4m8yx"
FIREBASE_API_KEY=your_key
FIREBASE_AUTH_DOMAIN=your_domain
FIREBASE_PROJECT_ID=your_project_id
```

Provide a safe template in the repository:

```text id="s6q2jw"
.env.example
```

with placeholder values only.

---

# 🤖 Machine Learning

The project uses **XGBoost** for its machine-learning component.

A production-quality README should document:

### Input Features

List the actual features passed into the model.

### Target

Explain exactly what the model predicts.

### Training

Document:

* Dataset
* Train/test split
* Preprocessing
* Feature engineering
* Hyperparameters
* Training process

### Evaluation

Include actual metrics from your test set.

| Metric    | Score |
| --------- | ----: |
| Accuracy  | `XX%` |
| Precision | `XX%` |
| Recall    | `XX%` |
| F1 Score  | `XX%` |

> Do not add placeholder values as if they were real results.

---

# 📊 Analytics

FitMind AI uses **Chart.js** to visualize user progress and weekly activity.

Potential tracked information includes:

```text id="k7m1as"
Workout Activity
       │
       ▼
Progress Data
       │
       ▼
Weekly Aggregation
       │
       ▼
Chart.js
       │
       ▼
Interactive Analytics
```

---

# 🔌 Backend API

Document the important endpoints here once their exact routes are confirmed.

Example format:

| Method | Endpoint | Purpose                         |
| ------ | -------- | ------------------------------- |
| `POST` | `/...`   | Generate workout recommendation |
| `POST` | `/...`   | Generate diet recommendation    |
| `POST` | `/...`   | ML prediction                   |
| `GET`  | `/...`   | Retrieve user progress          |
| `GET`  | `/...`   | Retrieve analytics              |

For each important endpoint, include:

```text id="r9x3fd"
Request
  ↓
Validation
  ↓
Business Logic / ML
  ↓
Response
```

---

# 🔒 Security & Privacy

FitMind AI handles user-related fitness information, so production deployment should consider:

* Authentication and authorization
* Secure Firebase configuration
* Input validation
* API rate limiting
* HTTPS
* Secure environment variables
* Appropriate access controls
* Minimal collection of personal data

Never commit:

```text id="x8z5qp"
.env
Firebase service-account JSON
API keys
Private credentials
```

---

# ⚠️ Disclaimer

FitMind AI is a **software and machine-learning project for educational and informational purposes**.

Its calculations, recommendations, and ML-based predictions should not be considered medical advice, diagnosis, or treatment recommendations.

Users should consult qualified healthcare or fitness professionals for individualized medical or dietary decisions.

---

# 🔮 Future Improvements

* [ ] Deploy frontend and backend
* [ ] Add automated API tests
* [ ] Add GitHub Actions CI
* [ ] Improve recommendation personalization
* [ ] Add model evaluation dashboard
* [ ] Add model versioning
* [ ] Add user progress history
* [ ] Add wearable/device integration
* [ ] Add nutrition database integration
* [ ] Add multilingual support
* [ ] Dockerize backend
* [ ] Add API documentation

---

# 🎯 What This Project Demonstrates

FitMind AI demonstrates the integration of several software-engineering and machine-learning components into one product:

```text id="c3w6ny"
React
  +
FastAPI
  +
Python
  +
Firebase
  +
XGBoost
  +
Data Visualization
  ↓
Full-Stack AI Application
```

### Key Engineering Areas

* 🧩 Full-stack application architecture
* ⚡ REST API development
* 🤖 Machine-learning integration
* 📊 Data visualization
* 🔐 Authentication
* 🧮 Algorithmic calculations
* 🎯 Recommendation logic
* 📱 User-focused product development

---

# 👩‍💻 Author

## Swastika Kumari

**AI/ML & Full-Stack Developer**

GitHub: https://github.com/swastikakumari9b44

LinkedIn: **www.linkedin.com/in/swastika-kumari-3525b7403

**

---

## ⭐ Project Summary

FitMind AI brings together **fitness calculations, personalized recommendations, machine learning, authentication, and progress analytics** in a single full-stack application.

The project explores how machine-learning and software-engineering components can be combined to create a personalized, data-driven user experience.

**Built with React • FastAPI • Python • Firebase • XGBoost • Chart.js**

## Screenshots


<img width="1870" height="857" alt="image" src="https://github.com/user-attachments/assets/a8f9d255-9052-4913-8199-80e51e0800f3" />
<img width="1536" height="902" alt="image" src="https://github.com/user-attachments/assets/7025ef68-170e-4288-a14b-1afc6697ac65" />
<img width="937" height="783" alt="image" src="https://github.com/user-attachments/assets/cd260b94-5920-4013-b849-f22a34e5a55e" />
<img width="1412" height="803" alt="image" src="https://github.com/user-attachments/assets/be7f9091-6787-4450-81c9-5daf13d2578d" />
<img width="1421" height="812" alt="image" src="https://github.com/user-attachments/assets/1192e563-7a95-4690-8817-90ababc8c90e" />
<img width="1447" height="806" alt="image" src="https://github.com/user-attachments/assets/e2332b88-fff2-45b6-9fb6-85de518d79da" />
<img width="1402" height="780" alt="image" src="https://github.com/user-attachments/assets/57ec2636-eba7-44de-b7d3-a5b40779a778" />
<img width="1680" height="900" alt="image" src="https://github.com/user-attachments/assets/27e33439-25e6-4048-8fd8-6604920edc74" />


## Installation

npm install

npm run dev
