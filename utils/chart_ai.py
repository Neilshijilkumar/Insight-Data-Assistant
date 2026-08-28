import streamlit as st
from google import genai


def configure_gemini():

    client = genai.Client(
        api_key=st.secrets["GEMINI_API_KEY"]
    )

    return client


def create_chart_summary(
    chart_type,
    df,
    x_column,
    y_column=None
):
    """
    Generate a summary of a specific chart
    that will be sent to Gemini for interpretation.
    """

    summary = f"""
Chart Summary

Chart Type:
{chart_type}

X-Axis Column:
{x_column}
"""

    if y_column is not None:

        summary += f"""
Y-Axis Column:
{y_column}

Y-Axis Statistics:
{df[y_column].describe().to_string()}
"""

    return summary


def create_chart_prompt(chart_summary):
    """
    Create a prompt that is sent to Gemini AI
    to interpret the chart summary.
    """

    prompt = f"""
You are an expert Business Intelligence Analyst.

Analyze the following chart summary.

Provide:

## Chart Overview
Briefly explain what the chart represents.

## Key Insights
Identify important patterns, trends, comparisons, or relationships.

## Outliers
Identify unusual values if present.
If there are no obvious outliers, say so.

## Business Insights
Explain what the findings could mean for a business.

## Recommendations
Give practical recommendations based on the available data.

Do not invent information that is not supported by the chart summary.

Chart Summary:
{chart_summary}
"""

    return prompt


def generate_chart_insights(
    chart_type,
    df,
    x_column,
    y_column=None
):

    chart_summary = create_chart_summary(
        chart_type=chart_type,
        df=df,
        x_column=x_column,
        y_column=y_column
    )

    prompt = create_chart_prompt(chart_summary)

    client = configure_gemini()

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text