import streamlit as st
import random

st.set_page_config(page_title="Archery Game", page_icon="🏹", layout="centered")

st.title("🏹 Archery Game")
st.write("Target ko hit karo aur score badhao.")

if "score" not in st.session_state:
    st.session_state.score = 0
if "shots" not in st.session_state:
    st.session_state.shots = 0
if "target" not in st.session_state:
    st.session_state.target = random.randint(1, 5)

st.subheader(f"Target Position: {st.session_state.target}")

choice = st.radio("Aap kaun sa position shoot karoge?", [1, 2, 3, 4, 5], horizontal=True)

col1, col2 = st.columns(2)

with col1:
    if st.button("Shoot Arrow"):
        st.session_state.shots += 1
        if choice == st.session_state.target:
            st.session_state.score += 1
            st.success("Hit! +1 score")
        else:
            st.error(f"Miss! Target tha {st.session_state.target}")
        st.session_state.target = random.randint(1, 5)

with col2:
    if st.button("Reset Game"):
        st.session_state.score = 0
        st.session_state.shots = 0
        st.session_state.target = random.randint(1, 5)
        st.info("Game reset ho gaya")

st.markdown("---")
st.metric("Score", st.session_state.score)
st.metric("Shots", st.session_state.shots)

if st.session_state.shots > 0:
    accuracy = (st.session_state.score / st.session_state.shots) * 100
    st.metric("Accuracy", f"{accuracy:.1f}%")
