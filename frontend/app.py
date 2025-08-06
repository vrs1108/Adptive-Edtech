import streamlit as st
import requests

st.title("AI-Powered Adaptive Learning")

page = st.sidebar.selectbox("Go to", ["Dashboard", "Content", "Quiz", "Feedback"])

API_BASE = "http://localhost:8000"

def safe_request(req_func, *args, **kwargs):
    try:
        res = req_func(*args, **kwargs)
        res.raise_for_status()  # Raise error for bad responses (4xx/5xx)
        st.json(res.json())
    except requests.exceptions.RequestException as e:
        st.error(f"Request failed: {e}")

if page == "Dashboard":
    st.subheader("Dashboard")
    user_id = st.text_input("Enter User ID")
    if st.button("Fetch Profile"):
        safe_request(requests.get, f"{API_BASE}/learner/profile/{user_id}")

elif page == "Content":
    st.subheader("Content Recommendation")
    user_id = st.text_input("User ID for content")
    if st.button("Recommend"):
        safe_request(requests.get, f"{API_BASE}/content/recommend/{user_id}")

elif page == "Quiz":
    st.subheader("Adaptive Quiz")
    user_id = st.text_input("User ID for quiz")
    topic = st.text_input("Topic")
    if st.button("Generate Quiz"):
        payload = {"user_id": user_id, "topic": topic}
        safe_request(requests.post, f"{API_BASE}/quiz/generate", json=payload)

elif page == "Feedback":
    st.subheader("Feedback Analysis")
    user_id = st.text_input("User ID for feedback")
    text = st.text_area("Enter feedback")
    if st.button("Analyze"):
        payload = {"user_id": user_id, "text": text}
        # Use POST instead of GET since you're sending a JSON body
        safe_request(requests.post, f"{API_BASE}/feedback/analyze", json=payload)
