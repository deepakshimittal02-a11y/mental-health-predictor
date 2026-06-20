# 🧠 Student Stress Level Predictor

A machine learning web app that predicts a student's stress level
(Low, Medium, or High) based on lifestyle, academic, and social factors.

Built with Python, Scikit-learn, and Streamlit.

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-Latest-red)
![Scikit-learn](https://img.shields.io/badge/ScikitLearn-Latest-orange)
![License](https://img.shields.io/badge/License-MIT-yellow)

## 🤖 What It Does
- Takes 20 lifestyle, academic, and psychological inputs
- Predicts stress level: Low, Medium, or High
- Shows probability breakdown for each stress category
- Provides a supportive message if high stress is predicted

## 🧠 ML Pipeline

### Data
- Student stress dataset with 20 features covering psychological,
  physiological, environmental, academic, and social factors
- Feature scaling applied before model training

### Features Used
Anxiety level, self esteem, mental health history, depression, headache,
blood pressure, sleep quality, breathing problems, noise level,
living conditions, safety, basic needs, academic performance, study load,
teacher-student relationship, future career concerns, social support,
peer pressure, extracurricular activities, bullying

## ⚙️ How to Run

1. Clone the repository
   git clone https://github.com/deepakshimittal02-a11y/mental-health-predictor.git
   cd mental-health-predictor

2. Install dependencies
   pip install -r requirements.txt

3. Run the app
   streamlit run app.py

4. Open browser at http://localhost:8501

## 📦 Project Structure
   mental-health-predictor/
   ├── app.py
   ├── requirements.txt
   ├── README.md
   ├── .gitignore
   ├── data/
   │   ├── processed_stress_data.csv
   │   └── StressLevelDataset.csv
   ├── model/
   │   ├── stress_model.pkl
   │   └── scaler.pkl
   └── notebooks/
       ├── 01_eda.ipynb
       ├── 02_preprocessing.ipynb
       └── 03_model_training.ipynb

## 🛠️ Tech Stack
- Python 3
- Streamlit (Web App)
- Scikit-learn (ML Model)
- Pandas and NumPy (Data Processing)
- Pickle (Model Saving)

## 🧠 What I Learned
- End-to-end ML classification project
- Feature scaling and preprocessing for psychological data
- Multi-class classification (Low, Medium, High stress)
- Building interactive ML web apps with Streamlit
- Presenting probability-based predictions to users

## ⚠️ Disclaimer
This is a predictive tool based on patterns in data, not a clinical
diagnosis. If you are experiencing high stress, please consider
speaking with a counselor or mental health professional.

## 👤 Author
**Deepakshi** — [GitHub](https://github.com/deepakshimittal02-a11y)

*Personal ML Project*