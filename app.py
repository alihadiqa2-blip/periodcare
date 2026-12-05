
import streamlit as st

# Page settings
st.set_page_config(
    page_title="PeriodCare",
    page_icon="🌸",
    layout="centered"
)

# App title
st.title("🌸 Welcome to PeriodCare")

st.subheader("Your personal menstrual health companion")

st.write(
    "PeriodCare helps you understand and track "
    "your menstrual cycle."
)

# User information
st.header("Let's get to know your cycle")

name = st.text_input("Your name")

cycle_length = st.number_input(
    "Average cycle length (days)",
    min_value=15,
    max_value=60,
    value=28
)

period_length = st.number_input(
    "Average period duration (days)",
    min_value=1,
    max_value=15,
    value=5
)

if st.button("Save my information"):
    if name:
        st.success(f"Welcome to PeriodCare, {name}! 🌷")
        st.write(f"Your cycle length: {cycle_length} days")
        st.write(f"Your period duration: {period_length} days")
    else:
        st.warning("Please enter your name.")

st.caption("PeriodCare | Learn, Track and Understand")
