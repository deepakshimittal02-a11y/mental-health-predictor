import streamlit as st
import pickle
import pandas as pd
import numpy as np

# Load model and scaler
model  = pickle.load(open('model/stress_model.pkl', 'rb'))
scaler = pickle.load(open('model/scaler.pkl', 'rb'))

# App config
st.set_page_config(page_title="Student Stress Predictor", page_icon="🧠")

st.title("🧠 Student Stress Level Predictor")
st.caption("Predict stress level based on lifestyle, academic, and social factors")
st.divider()

st.write("Rate the following — **0 = Lowest, 5 = Highest** (unless noted otherwise)")

col1, col2 = st.columns(2)

with col1:
    anxiety_level = st.slider(
        "Anxiety Level (0-21)", 0, 21, 10,
        help="0 = No anxiety at all, 21 = Extremely high anxiety"
    )
    self_esteem = st.slider(
        "Self Esteem (0-30)", 0, 30, 15,
        help="0 = Very low self-esteem, 30 = Very high self-esteem"
    )
    mental_health_history = st.selectbox(
        "Mental Health History?", ["No", "Yes"],
        help="Have you been diagnosed with a mental health condition before?"
    )
    depression = st.slider(
        "Depression Level (0-27)", 0, 27, 10,
        help="0 = No depressive symptoms, 27 = Severe depressive symptoms"
    )
    headache = st.slider(
        "Headache Frequency (0-5)", 0, 5, 2,
        help="0 = Never, 5 = Very frequently (almost daily)"
    )
    blood_pressure = st.slider(
        "Blood Pressure Level (1-3)", 1, 3, 2,
        help="1 = Low/Normal, 2 = Slightly elevated, 3 = High"
    )
    sleep_quality = st.slider(
        "Sleep Quality (0-5)", 0, 5, 3,
        help="0 = Very poor sleep, 5 = Excellent sleep quality"
    )
    breathing_problem = st.slider(
        "Breathing Problems (0-5)", 0, 5, 2,
        help="0 = None, 5 = Severe breathing difficulties"
    )
    noise_level = st.slider(
        "Noise Level in Environment (0-5)", 0, 5, 2,
        help="0 = Very quiet, 5 = Very noisy surroundings"
    )
    living_conditions = st.slider(
        "Living Conditions (0-5)", 0, 5, 3,
        help="0 = Very poor conditions, 5 = Excellent conditions"
    )

with col2:
    safety = st.slider(
        "Sense of Safety (0-5)", 0, 5, 3,
        help="0 = Feel very unsafe, 5 = Feel completely safe"
    )
    basic_needs = st.slider(
        "Basic Needs Met (0-5)", 0, 5, 3,
        help="0 = Needs not met at all, 5 = All needs fully met"
    )
    academic_performance = st.slider(
        "Academic Performance (0-5)", 0, 5, 3,
        help="0 = Very poor performance, 5 = Excellent performance"
    )
    study_load = st.slider(
        "Study Load (0-5)", 0, 5, 2,
        help="0 = Very light workload, 5 = Extremely heavy workload"
    )
    teacher_student_relationship = st.slider(
        "Teacher-Student Relationship (0-5)", 0, 5, 3,
        help="0 = Very poor relationship, 5 = Excellent relationship"
    )
    future_career_concerns = st.slider(
        "Future Career Concerns (0-5)", 0, 5, 2,
        help="0 = Not worried at all, 5 = Extremely worried"
    )
    social_support = st.slider(
        "Social Support (0-3)", 0, 3, 2,
        help="0 = No support system, 3 = Strong support system"
    )
    peer_pressure = st.slider(
        "Peer Pressure (0-5)", 0, 5, 2,
        help="0 = No pressure felt, 5 = Extreme peer pressure"
    )
    extracurricular_activities = st.slider(
        "Extracurricular Involvement (0-5)", 0, 5, 2,
        help="0 = No involvement, 5 = Heavily involved"
    )
    bullying = st.slider(
        "Bullying Experience (0-5)", 0, 5, 1,
        help="0 = Never experienced, 5 = Frequently experienced"
    )

st.divider()

if st.button("Predict Stress Level 🔍", use_container_width=True):

    input_data = pd.DataFrame({
        'anxiety_level': [anxiety_level],
        'self_esteem': [self_esteem],
        'mental_health_history': [1 if mental_health_history == "Yes" else 0],
        'depression': [depression],
        'headache': [headache],
        'blood_pressure': [blood_pressure],
        'sleep_quality': [sleep_quality],
        'breathing_problem': [breathing_problem],
        'noise_level': [noise_level],
        'living_conditions': [living_conditions],
        'safety': [safety],
        'basic_needs': [basic_needs],
        'academic_performance': [academic_performance],
        'study_load': [study_load],
        'teacher_student_relationship': [teacher_student_relationship],
        'future_career_concerns': [future_career_concerns],
        'social_support': [social_support],
        'peer_pressure': [peer_pressure],
        'extracurricular_activities': [extracurricular_activities],
        'bullying': [bullying]
    })

    input_scaled = scaler.transform(input_data)

    prediction = model.predict(input_scaled)[0]
    proba = model.predict_proba(input_scaled)[0]

    labels = ['Low Stress', 'Medium Stress', 'High Stress']

    st.subheader("Prediction Result")

    if prediction == 0:
        st.success(f"🟢 Predicted: **Low Stress**")
    elif prediction == 1:
        st.warning(f"🟡 Predicted: **Medium Stress**")
    else:
        st.error(f"🔴 Predicted: **High Stress**")

    st.write("**Probability breakdown:**")
    for i, label in enumerate(labels):
        st.write(f"{label}: {round(proba[i]*100, 1)}%")
        st.progress(float(proba[i]))

    if prediction == 2:
        st.info("⚠️ If you're experiencing high stress, please consider speaking with a counselor or mental health professional.")

    st.divider()
    st.caption("⚠️ This is a predictive tool based on patterns in data, not a clinical diagnosis.")