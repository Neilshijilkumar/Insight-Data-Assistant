# ==========================================================
# loader.py
# Purpose: Load CSV, Excel or JSON datasets
# ==========================================================

import pandas as pd


def load_dataset(uploaded_file):
    """
    Reads an uploaded CSV, Excel or JSON file
    and returns a Pandas DataFrame.

    Parameters:
        uploaded_file : UploadedFile
            File received from Streamlit

    Returns:
        pandas.DataFrame
            Loaded dataset

        None
            If loading fails
    """

    try:

        # Read CSV File
        if uploaded_file.name.endswith(".csv"):

            dataframe = pd.read_csv(
                uploaded_file,
                sep=None,
                engine="python"
            )

        # Read Excel File
        elif uploaded_file.name.endswith(".xlsx"):

            dataframe = pd.read_excel(
                uploaded_file,
                engine="openpyxl"
            )

        # Read JSON File
        elif uploaded_file.name.endswith(".json"):

            dataframe = pd.read_json(
                uploaded_file
            )

        # Unsupported File
        else:

            return None

        return dataframe

    except Exception:

        return None