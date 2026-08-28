import streamlit as st 
from google import genai 
def configure_gemini(): 
    client=genai.Client( 
        api_key=st.secrets["GEMINI_API_KEY"],) 
    return client 
def test_connection(): 
 
    client = configure_gemini() 
 
    response = client.models.generate_content( 
        model="gemini-2.5-flash", 
        contents="Say hello in one sentence." 
    ) 
 
    return response.text 
 
def generate_dataset_summary(df): 
    """ 
    Generate a text summary of the uploaded dataset 
    that will be sent to Gemini for analysis. 
    """ 
 
    missing_values = df.isnull().sum() 
 
    duplicate_rows = df.duplicated().sum() 
 
    summary = f""" 
    Dataset Summary 
 
Rows: {df.shape[0]} 
 
Columns: {df.shape[1]} 
 
Column Names: 
{", ".join(df.columns.tolist())} 
 
Column Data Types: 
{df.dtypes.to_string()} 
 
Missing Values: 
{missing_values.to_string()} 
 
Duplicate Rows: 
{duplicate_rows} 
 
Numerical Statistics: 
{df.describe().to_string()} 
""" 
 
    return summary 
def generate_ai_insights(df): 
    """ 
    Generate AI insights for the uploaded dataset 
    that will be sent to Gemini for analysis. 
    """ 
 
    data_summary = generate_dataset_summary(df) 
 
    client=configure_gemini() 
    prompt=f""" 
You are an Ai data analyst and Buisness intellignet analyst. 
Analyse the follwwing dataset summary: 
##Dataset overview 
## Data Quality Assessment 
## Data Insights 
##Suitable machine learning problems 
##Buisness Recommendations 
Dataset summary: 
{data_summary} 
""" 
     
    response = client.models.generate_content( 
        model="gemini-2.5-flash", 
        contents=prompt 
    ) 
 
    return response.text 
