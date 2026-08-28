"""
==========================================================
cleaner.py
Purpose : Dataset Cleaning Utilities
Project : InsightPilot AI
==========================================================
"""

import os
import pandas as pd


# ==========================================================
# Missing Value Summary
# ==========================================================

def get_missing_summary(df):
    """
    Returns missing values for each column.
    """
    return df.isnull().sum()


# ==========================================================
# Fill Numeric Missing Values (Mean)
# ==========================================================

def fill_numeric_mean(df):

    cleaned_df = df.copy()

    numeric_columns = cleaned_df.select_dtypes(
        include=["number"]
    ).columns

    for column in numeric_columns:
        cleaned_df[column] = cleaned_df[column].fillna(
            cleaned_df[column].mean()
        )

    return cleaned_df


# ==========================================================
# Fill Numeric Missing Values (Median)
# ==========================================================

def fill_numeric_median(df):

    cleaned_df = df.copy()

    numeric_columns = cleaned_df.select_dtypes(
        include=["number"]
    ).columns

    for column in numeric_columns:
        cleaned_df[column] = cleaned_df[column].fillna(
            cleaned_df[column].median()
        )

    return cleaned_df


# ==========================================================
# Fill Categorical Missing Values (Mode)
# ==========================================================

def fill_categorical_mode(df):

    cleaned_df = df.copy()

    categorical_columns = cleaned_df.select_dtypes(
        include=["object", "category"]
    ).columns

    for column in categorical_columns:

        mode_value = cleaned_df[column].mode()

        if not mode_value.empty:
            cleaned_df[column] = cleaned_df[column].fillna(
                mode_value[0]
            )

    return cleaned_df


# ==========================================================
# Remove Duplicate Rows
# ==========================================================

def remove_duplicates(df):

    return df.drop_duplicates()


# ==========================================================
# Remove Rows with Missing Values
# ==========================================================

def drop_missing_rows(df):

    return df.dropna()


# ==========================================================
# Remove Completely Empty Columns
# ==========================================================

def drop_missing_columns(df):

    return df.dropna(axis=1, how="all")


# ==========================================================
# Remove Extra Spaces
# ==========================================================

def strip_whitespace(df):

    cleaned_df = df.copy()

    text_columns = cleaned_df.select_dtypes(
        include=["object"]
    ).columns

    for column in text_columns:
        cleaned_df[column] = cleaned_df[column].str.strip()

    return cleaned_df


# ==========================================================
# Standardize Column Names
# ==========================================================

def standardize_column_names(df):

    cleaned_df = df.copy()

    cleaned_df.columns = (
        cleaned_df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
        .str.replace("-", "_")
    )

    return cleaned_df


# ==========================================================
# Convert Date Columns Automatically
# ==========================================================

def convert_dates(df):

    cleaned_df = df.copy()

    for column in cleaned_df.columns:

        if cleaned_df[column].dtype == "object":

            try:
                cleaned_df[column] = pd.to_datetime(
                    cleaned_df[column]
                )

            except Exception:
                pass

    return cleaned_df


# ==========================================================
# Automatic Cleaning Pipeline
# ==========================================================

def clean_dataset(
    df,
    numeric_method="mean",
    fill_categorical=True,
    remove_duplicate_rows=True,
    remove_empty_rows=False,
    remove_empty_columns=False,
    strip_spaces=True,
    standardize_columns=True,
    convert_date_columns=True,
):
    """
    Performs automatic dataset cleaning.
    """

    cleaned_df = df.copy()

    if remove_duplicate_rows:
        cleaned_df = remove_duplicates(cleaned_df)

    if numeric_method.lower() == "mean":
        cleaned_df = fill_numeric_mean(cleaned_df)

    elif numeric_method.lower() == "median":
        cleaned_df = fill_numeric_median(cleaned_df)

    if fill_categorical:
        cleaned_df = fill_categorical_mode(cleaned_df)

    if remove_empty_rows:
        cleaned_df = drop_missing_rows(cleaned_df)

    if remove_empty_columns:
        cleaned_df = drop_missing_columns(cleaned_df)

    if strip_spaces:
        cleaned_df = strip_whitespace(cleaned_df)

    if standardize_columns:
        cleaned_df = standardize_column_names(cleaned_df)

    if convert_date_columns:
        cleaned_df = convert_dates(cleaned_df)

    return cleaned_df


# ==========================================================
# Cleaning Report
# ==========================================================

def generate_cleaning_report(original_df, cleaned_df):

    report = {

        "Original Rows":
            len(original_df),

        "Cleaned Rows":
            len(cleaned_df),

        "Original Columns":
            len(original_df.columns),

        "Cleaned Columns":
            len(cleaned_df.columns),

        "Missing Values Before":
            int(original_df.isnull().sum().sum()),

        "Missing Values After":
            int(cleaned_df.isnull().sum().sum()),

        "Duplicate Rows Before":
            int(original_df.duplicated().sum()),

        "Duplicate Rows After":
            int(cleaned_df.duplicated().sum()),

        "Memory Before (MB)":
            round(
                original_df.memory_usage(deep=True).sum()
                / (1024 * 1024),
                2,
            ),

        "Memory After (MB)":
            round(
                cleaned_df.memory_usage(deep=True).sum()
                / (1024 * 1024),
                2,
            ),
    }

    return report


# ==========================================================
# Save Cleaned Dataset
# ==========================================================

def save_dataset(
    df,
    file_name,
    output_folder="exports/cleaned_data",
):

    os.makedirs(output_folder, exist_ok=True)

    file_path = os.path.join(
        output_folder,
        file_name,
    )

    extension = file_name.split(".")[-1].lower()

    if extension == "csv":

        df.to_csv(
            file_path,
            index=False,
        )

    elif extension == "xlsx":

        df.to_excel(
            file_path,
            index=False,
        )

    elif extension == "json":

        df.to_json(
            file_path,
            orient="records",
            indent=4,
        )

    elif extension == "parquet":

        df.to_parquet(
            file_path,
            index=False,
        )

    else:

        raise ValueError(
            f"Unsupported file format: {extension}"
        )

    return file_path
