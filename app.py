import streamlit as st

# Page config
st.set_page_config(
    page_title="AI Enterprise Poster Generator",
    page_icon="🧠",
    layout="centered"
)

st.title("🧠 AI Enterprise Poster Generator")
st.subheader("Generate brand-safe posters for corporate communication")

st.markdown("---")

# User Inputs
prompt = st.text_area(
    "Enter your poster topic",
    placeholder="e.g. Internal Hackathon Announcement",
    height=100
)

tone = st.selectbox(
    "Select tone",
    ["Formal", "Friendly", "Light Humor"]
)

role = st.selectbox(
    "Target audience",
    ["HR", "Manager", "Engineer"]
)

generate = st.button("🎨 Generate Poster")

# Placeholder logic
if generate:
    if prompt.strip() == "":
        st.warning("Please enter a poster topic.")
    else:
        st.success("Inputs received successfully!")
        st.write("**Topic:**", prompt)
        st.write("**Tone:**", tone)
        st.write("**Audience:**", role)

        st.info("AI generation will be added next 🚀")
