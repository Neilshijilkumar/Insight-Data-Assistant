import streamlit as st
from google import genai

def configure_gemini():

    client = genai.Client(
        api_key=st.secrets["GEMINI_API_KEY"]
    )

    return client
def create_chat_context(df):
    """
    Create a summary of the dataset that Gemini
    can use when answering user questions.
    """

    context = f"""
Dataset Information

Rows: {df.shape[0]}
Columns: {df.shape[1]}

Column Names:
{", ".join(df.columns.tolist())}

Column Data Types:
{df.dtypes.to_string()}

Missing Values:
{df.isnull().sum().to_string()}

Duplicate Rows:
{df.duplicated().sum()}

Numerical Statistics:
{df.describe().to_string()}
"""

    return context
def generate_chat_response(df, user_question):

    context = create_chat_context(df)

    prompt = f"""
You are InsightPilot AI, an AI Business Intelligence Assistant.

Answer the user's question using the dataset information provided below.

Dataset Context:
{context}

User Question:
{user_question}

Instructions:
- Give a clear and concise answer.
- Base your answer on the dataset context.
- If the dataset does not contain enough information, say so.
- Give practical business recommendations when appropriate.
- Do not invent data.

Answer:
"""

    client = configure_gemini()

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text
