import os
import streamlit as st
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

st.set_page_config(
    page_title="AI Drug Interaction Checker",
    page_icon="💊",
    layout="centered"
)

st.title("💊 AI Drug Interaction Checker")

st.write(
    "Analyze potential drug-drug interactions and generate a structured clinical safety report."
)

st.warning("For educational purposes only. Not medical advice.")

col1, col2 = st.columns(2)

with col1:
    drug1 = st.text_input("Drug 1", placeholder="e.g. Warfarin")

with col2:
    drug2 = st.text_input("Drug 2", placeholder="e.g. Aspirin")

st.caption("Example: Warfarin + Aspirin, Metformin + Contrast media, Simvastatin + Clarithromycin")

if st.button("Check Interaction"):

    if not drug1.strip() or not drug2.strip():
        st.error("Please enter both medications.")
    else:

        with st.spinner("Analyzing interaction..."):

            response = client.chat.completions.create(
                model="gpt-4.1-mini",
                messages=[
                    {
                        "role": "system",
                        "content": """
You are a clinical pharmacology education assistant.

You do not give personal medical advice.
You explain possible drug-drug interactions for educational purposes only.
Always recommend consulting a licensed clinician or pharmacist for real medication decisions.
"""
                    },
                    {
                        "role": "user",
                        "content": f"""
Analyze the potential interaction between these two medications.

Drug 1: {drug1}
Drug 2: {drug2}

Provide output in this format:

## Interaction Severity
Classify as: Mild / Moderate / Severe / Unknown

## Interaction Summary
Briefly explain whether an interaction is expected.

## Mechanism
Explain the pharmacologic or clinical mechanism.

## Possible Risks
List key patient safety risks.

## Clinical Recommendation
Explain what a clinician or pharmacist may consider.

## Monitoring
List what should be monitored.

## Disclaimer
State that this is educational only and not medical advice.

Keep the response concise, structured, and clinically clear.
"""
                    }
                ]
            )

            st.subheader("Clinical Interaction Report")
            st.markdown(response.choices[0].message.content)