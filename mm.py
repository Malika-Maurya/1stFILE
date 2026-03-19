# ArchiTECH - Python Version (Streamlit App)
# Run using: streamlit run app.py

import streamlit as st
from PIL import Image

st.set_page_config(page_title="ArchiTECH", layout="centered")

# Session state
if "step" not in st.session_state:
    st.session_state.step = "landing"

# Landing Page
if st.session_state.step == "landing":
    st.title("ArchiTECH")
    st.subheader("AI-powered room redesign")
    st.write("Scan your room, set your budget, and transform your space instantly.")

    if st.button("Start Designing"):
        st.session_state.step = "scan"

# Scan Page
elif st.session_state.step == "scan":
    st.header("Scan Your Room")
    uploaded_file = st.file_uploader("Upload an image of your room", type=["jpg", "png"])

    if uploaded_file:
        image = Image.open(uploaded_file)
        st.image(image, caption="Uploaded Room", use_column_width=True)

        if st.button("Next"):
            st.session_state.step = "budget"

# Budget Page
elif st.session_state.step == "budget":
    st.header("Set Your Budget")
    budget = st.number_input("Enter your budget (₹)", min_value=1000, step=500)

    if st.button("Generate Design"):
        st.session_state.budget = budget
        st.session_state.step = "result"

# Result Page
elif st.session_state.step == "result":
    st.header("Your Redesigned Room")
    st.write(f"AI-generated design based on your budget ₹{st.session_state.budget}")

    st.info("(Placeholder) Suggested changes:\n- Light wall paint\n- Minimal furniture layout\n- Modern curtains")

    if st.button("Continue"):
        st.session_state.step = "feedback"

# Feedback Page
elif st.session_state.step == "feedback":
    st.header("We Value Your Feedback")
    feedback = st.text_area("How was your experience?")

    if st.button("Submit"):
        st.success("Thank you for your feedback!")
        st.session_state.step = "landing"
