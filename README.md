# 🏡 House Price Prediction System (End-to-End ML Project)

A complete end-to-end Machine Learning system that predicts house prices based on real estate features such as income, house age, number of rooms, bedrooms, and population.

This project simulates a real-world ML production pipeline including data analysis, model training, API deployment, frontend UI, and Docker containerization.

---

# 🚀 Problem Statement

Real estate companies need a fast and reliable way to estimate property prices based on area-level and structural features.

This system predicts house prices instantly using a trained ML model.

---

# 🧠 Business Understanding

Instead of just building a model, the goal is to:

- Understand which features influence house prices
- Build a reliable prediction system
- Deploy it as a usable product (not just a notebook)

---

# 📊 Dataset Features

- Avg. Area Income
- Avg. Area House Age
- Avg. Area Number of Rooms
- Avg. Area Number of Bedrooms
- Area Population
- Price (Target)

---

# 🏗️ System Architecture

User → Frontend (HTML/CSS/JS) → FastAPI → ML Model → Prediction

---

# ⚙️ Tech Stack

- Python
- Pandas, NumPy, Scikit-Learn
- FastAPI
- HTML, CSS, JavaScript
- SQLite (for analysis)

---

# 📦 Project Structure
house-price-prediction/
│
├── api/ # FastAPI backend
├── frontend/ # UI (HTML, CSS, JS)
├── models/ # Trained model + scaler
├── src/ # ML pipeline code
├── sql/ # Data analysis queries
├── data/ # Dataset
├── requirements.txt
└── README.md
