# Insight Data Assistant

AI-Powered Business Intelligence Copilot

## Overview

Insight Data Assistant is a Streamlit-based application that helps users analyze datasets using automated data profiling, data cleaning, interactive visualizations, and Gemini-powered AI insights.

## Features

- Upload CSV, Excel, and JSON datasets
- Automatic dataset profiling
- Missing value detection
- Duplicate row detection
- Data cleaning
- Interactive Plotly dashboards
- AI-generated business insights
- AI-powered chart interpretation
- Chat with uploaded dataset

## Technologies

- Python
- Streamlit
- Pandas
- NumPy
- Plotly
- Google Gemini API
- OpenPyXL

## Project Structure

```text
InsightPilot-AI/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── utils/
│   ├── loader.py
│   ├── analysis.py
│   ├── cleaner.py
│   ├── charts.py
│   ├── ai_insights.py
│   ├── chart_ai.py
│   └── chat_ai.py
│
└── .streamlit/
    └── secrets.toml
