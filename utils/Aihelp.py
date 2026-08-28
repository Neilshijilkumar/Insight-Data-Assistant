"""
AI Helper Functions
InsightPilot AI
"""

def create_business_prompt(dataset_summary):
    """
    Create the prompt that will be sent to Gemini.
    """

    prompt = f"""
You are an expert AI Data Analyst and Business Intelligence Consultant.

Analyze the following dataset summary.

Generate a professional report using these sections:

## 📊 Dataset Overview
Summarize the dataset.

## 🧹 Data Quality Assessment
Mention:
- Missing values
- Duplicate rows
- Data type issues
- Outliers (if identifiable)

## 📈 Key Insights
Mention important trends and observations.

## 🤖 Suitable Machine Learning Problems
Suggest possible ML tasks like:
- Classification
- Regression
- Clustering
- Time Series

Explain why.

## 💼 Business Recommendations
Provide actionable business recommendations based on the data.

Dataset Summary:

{dataset_summary}
"""

    return prompt


def clean_ai_response(response):
    """
    Clean the AI response before displaying.
    """

    return response.strip()


def create_chat_prompt(question, dataset_summary):
    """
    Prompt template for future Chat with Data feature.
    """

    return f"""
Dataset Summary:

{dataset_summary}

User Question:

{question}

Answer the question using only the dataset information.
"""