import streamlit as st
from ml_engine import train_model, predict_category
from prompt_engineering import build_prompt
from knowledge_base import KNOWLEDGE_BASE

st.set_page_config(page_title="ML Expert Guidance", layout="wide")

st.title("🧠 Machine Learning Expert Guidance System")
st.write("Ask any question. The system predicts the category using Machine Learning and generates an expert guidance prompt.")

model, vectorizer = train_model()

question = st.text_area("Enter your question:", height=150)

if st.button("Generate Expert Guidance"):
    if question.strip():
        category = predict_category(question, model, vectorizer)

        prompt = build_prompt(question, category)

        guidance = KNOWLEDGE_BASE.get(category, "No guidance available.")

        st.subheader("Predicted Category")
        st.success(category)

        st.subheader("Prompt Engineering Construction")
        st.code(prompt, language="text")

        st.subheader("Expert Guidance")
        st.info(guidance)

        st.subheader("Suggested Learning Resources")
        st.markdown("""
- https://scikit-learn.org/
- https://huggingface.co/
- https://platform.openai.com/docs
- https://www.tensorflow.org/
- https://www.kaggle.com/
        """)
    else:
        st.warning("Please enter a question.")