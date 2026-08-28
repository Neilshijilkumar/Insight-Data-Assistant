# ==========================================================
# analysis.py
# Purpose: Analyze the uploaded dataset
# ==========================================================
def analyze_dataset(dataframe):
    "Return the number of rows and columns in the dataset."
    return dataframe.shape
def get_column_names(dataframe):
    "Return the list of column names of the dataset."
    return dataframe.columns.tolist()
def get_column_types(dataframe):
    "Return the data types of each column in the dataset."
    return dataframe.dtypes
def get_missing_values(dataframe):
    "Return the number of missing values in each column of the dataset."
    return dataframe.isnull().sum()
def duplicate_counts(dataframe):
    "Return the number of duplicate rows in the dataset."
    return dataframe.duplicated().sum()
def memory_usage(dataframe):
    "Return the memory usage of the dataset in MB."
    memory = dataframe.memory_usage(deep=True).sum()
    return round(memory / (1024 ** 2), 2)  # Convert bytes to MB and round to 2 decimal places

