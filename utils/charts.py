import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
def detect_numerical_columns(df):
    """
    Detect all numerical columns in the dataset.

    Parameters
    ----------
    df : pandas.DataFrame

    Returns
    -------
    list
        List of numerical column names.
    """

    numerical_columns = df.select_dtypes(
        include=["number"]
    ).columns.tolist()

    return numerical_columns
def detect_categorical_columns(df):
    """
    Detect all categorical columns.

    Parameters
    ----------
    df : pandas.DataFrame

    Returns
    -------
    list
        List of categorical column names.
    """

    categorical_columns = df.select_dtypes(
        include=["object", "category"]
    ).columns.tolist()

    return categorical_columns
def detect_datetime_columns(df):
    """
    Detect datetime columns.

    Parameters
    ----------
    df : pandas.DataFrame

    Returns
    -------
    list
        List of datetime columns.
    """

    datetime_columns = df.select_dtypes(
        include=["datetime", "datetime64[ns]"]
    ).columns.tolist()

    return datetime_columns
def detect_boolean_columns(df):
    """
    Detect boolean columns.

    Parameters
    ----------
    df : pandas.DataFrame

    Returns
    -------
    list
        List of boolean columns.
    """

    boolean_columns = df.select_dtypes(
        include=["bool"]
    ).columns.tolist()

    return boolean_columns
def detect_identifier_columns(df):
    """
    Detect identifier columns.
    """

    id_columns = []

    keywords = [
        "id",
        "passengerid",
        "customerid",
        "employeeid",
        "orderid",
        "productid",
        "userid",
        "passenger_id",
        "customer_id",
        "employee_id",
        "order_id",
        "product_id",
        "user_id",
    ]

    for column in df.columns:
        name = column.lower().replace(" ", "").replace("-", "").replace("_", "")

        if any(keyword.replace("_", "") in name for keyword in keywords):
            id_columns.append(column)

    return id_columns
def detect_high_cardinality_columns(
    df,
    threshold=50,
):
    """
    Detect categorical columns having many unique values.

    Parameters
    ----------
    threshold : int

    Returns
    -------
    list
    """

    high_cardinality = []

    categorical_columns = detect_categorical_columns(df)

    for column in categorical_columns:

        if df[column].nunique() > threshold:

            high_cardinality.append(column)

    return high_cardinality
# ==========================================================
# Detect Chart Candidates
# ==========================================================

def detect_chart_candidates(df):
    """
    Analyze the dataset and recommend the best columns
    for different chart types.

    Returns
    -------
    dict
        Dictionary containing chart recommendations.
    """

    numeric_columns = detect_numerical_columns(df)
    categorical_columns = detect_categorical_columns(df)
    datetime_columns = detect_datetime_columns(df)
    identifier_columns = detect_identifier_columns(df)
    high_cardinality_columns = detect_high_cardinality_columns(df)

    # Remove identifier columns
    numeric_columns = [
        column
        for column in numeric_columns
        if column not in identifier_columns
    ]
    continuous_columns = []

    for column in numeric_columns:

    # Skip binary / low-cardinality numeric columns
        if df[column].nunique() > 5:
            continuous_columns.append(column)

    categorical_columns = [
        column
        for column in categorical_columns
        if column not in high_cardinality_columns
    ]

    recommendations = {

        "numeric_columns": numeric_columns,

        "categorical_columns": categorical_columns,

        "datetime_columns": datetime_columns,

        "identifier_columns": identifier_columns,

        "high_cardinality_columns": high_cardinality_columns,

        "histogram":continuous_columns[:3],

        "boxplot": continuous_columns[:3],

        "scatter": (
            continuous_columns[:2]
            if len(continuous_columns) >= 2
            else []
        ),

        "heatmap": numeric_columns,

        "pie": (
            categorical_columns[0]
            if categorical_columns
            else None
        ),

        "bar": (
            (
                categorical_columns[0],
                continuous_columns[0]
            )
            if categorical_columns and continuous_columns
            else None
        ),

        "line": (
            (
                datetime_columns[0],
                continuous_columns[0]
            )
            if datetime_columns and continuous_columns
            else None
        )
    }

    return recommendations
# ==========================================================
# Histogram
# ==========================================================

def create_histogram(df, column):
    """
    Create an interactive histogram for a numeric column.

    Parameters
    ----------
    df : pandas.DataFrame
        Input dataset.

    column : str
        Numeric column to visualize.

    Returns
    -------
    plotly.graph_objects.Figure
        Histogram figure.
    """

    # Validate column
    if column not in df.columns:
        raise ValueError(f"Column '{column}' not found in dataset.")

    # Validate numeric datatype
    if not pd.api.types.is_numeric_dtype(df[column]):
        raise ValueError(f"'{column}' is not a numeric column.")

    # Create histogram
    fig = px.histogram(
        df,
        x=column,
        nbins=30,
        title=f"Distribution of {column}",
        marginal="box",      # Shows boxplot above histogram
        opacity=0.85,
    )

    # Improve layout
    fig.update_layout(
        template="plotly_white",
        xaxis_title=column,
        yaxis_title="Count",
        title_x=0.5,
        height=500,
    )

    return fig
# ==========================================================
# Bar Chart
# ==========================================================

def create_bar_chart(
    df,
    category_column,
    numeric_column,
):
    """
    Create an interactive bar chart.

    Parameters
    ----------
    df : pandas.DataFrame

    category_column : str

    numeric_column : str

    Returns
    -------
    plotly.graph_objects.Figure
    """

    # Validate columns
    if category_column not in df.columns:
        raise ValueError(
            f"{category_column} not found."
        )

    if numeric_column not in df.columns:
        raise ValueError(
            f"{numeric_column} not found."
        )

    # Group data
    grouped_df = (
        df.groupby(category_column)[numeric_column]
        .mean()
        .reset_index()
        .sort_values(
            by=numeric_column,
            ascending=False,
        )
    )

    # Create chart
    fig = px.bar(
        grouped_df,
        x=category_column,
        y=numeric_column,
        title=f"{numeric_column} by {category_column}",
        text_auto=".2f",
    )

    fig.update_layout(
        template="plotly_white",
        title_x=0.5,
        xaxis_title=category_column,
        yaxis_title=numeric_column,
        height=500,
    )

    return fig
# ==========================================================
# Scatter Plot
# ==========================================================

def create_scatter_plot(
    df,
    x_column,
    y_column,
):
    """
    Create an interactive scatter plot.

    Parameters
    ----------
    df : pandas.DataFrame

    x_column : str
        Numeric column for X-axis.

    y_column : str
        Numeric column for Y-axis.

    Returns
    -------
    plotly.graph_objects.Figure
    """

    # Validate columns
    if x_column not in df.columns:
        raise ValueError(
            f"{x_column} not found."
        )

    if y_column not in df.columns:
        raise ValueError(
            f"{y_column} not found."
        )

    # Validate numeric columns
    if not pd.api.types.is_numeric_dtype(df[x_column]):
        raise ValueError(
            f"{x_column} must be numeric."
        )

    if not pd.api.types.is_numeric_dtype(df[y_column]):
        raise ValueError(
            f"{y_column} must be numeric."
        )

    # Create scatter plot
    fig = px.scatter(
        df,
        x=x_column,
        y=y_column,
        title=f"{y_column} vs {x_column}",
        opacity=0.7,
        trendline="ols",      # Regression line
    )

    # Update layout
    fig.update_layout(
        template="plotly_white",
        title_x=0.5,
        xaxis_title=x_column,
        yaxis_title=y_column,
        height=500,
    )

    return fig
# ==========================================================
# Line Chart
# ==========================================================

def create_line_chart(
    df,
    date_column,
    numeric_column,
):
    """
    Create an interactive line chart.
    """

    if date_column not in df.columns:
        raise ValueError(f"{date_column} not found.")

    if numeric_column not in df.columns:
        raise ValueError(f"{numeric_column} not found.")

    plot_df = df.copy()

    plot_df = plot_df.sort_values(date_column)

    fig = px.line(
        plot_df,
        x=date_column,
        y=numeric_column,
        markers=True,
        title=f"{numeric_column} Over Time",
    )

    fig.update_layout(
        template="plotly_white",
        title_x=0.5,
        height=500,
    )

    return fig
# ==========================================================
# Box Plot
# ==========================================================

def create_box_plot(
    df,
    numeric_column,
):
    """
    Create an interactive box plot.
    """

    if numeric_column not in df.columns:
        raise ValueError(f"{numeric_column} not found.")

    fig = px.box(
        df,
        y=numeric_column,
        title=f"Box Plot of {numeric_column}",
        points="outliers",
    )

    fig.update_layout(
        template="plotly_white",
        title_x=0.5,
        height=500,
    )

    return fig
# ==========================================================
# Pie Chart
# ==========================================================

def create_pie_chart(
    df,
    category_column,
):
    """
    Create an interactive pie chart.
    """

    if category_column not in df.columns:
        raise ValueError(f"{category_column} not found.")

    plot_df = (
        df[category_column]
        .value_counts()
        .reset_index()
    )

    plot_df.columns = [
        category_column,
        "Count",
    ]

    fig = px.pie(
        plot_df,
        names=category_column,
        values="Count",
        title=f"{category_column} Distribution",
        hole=0.35,
    )

    fig.update_layout(
        template="plotly_white",
        title_x=0.5,
        height=500,
    )

    return fig
# ==========================================================
# Correlation Heatmap
# ==========================================================

def create_correlation_heatmap(df):
    """
    Create a correlation heatmap.
    """

    numeric_df = df.select_dtypes(
        include=["number"]
    )

    correlation = numeric_df.corr()

    fig = go.Figure(
        data=go.Heatmap(
            z=correlation.values,
            x=correlation.columns,
            y=correlation.columns,
            colorscale="RdBu",
            zmin=-1,
            zmax=1,
            text=correlation.round(2).values,
            texttemplate="%{text}",
        )
    )

    fig.update_layout(
        title="Correlation Heatmap",
        template="plotly_white",
        title_x=0.5,
        height=650,
    )

    return fig
# ==========================================================
# Automatic Dashboard Generator
# ==========================================================

def generate_dashboard(df):
    """
    Automatically generate an interactive dashboard
    based on the uploaded dataset.

    Returns
    -------
    dict
        Dictionary containing Plotly figures.
    """

    dashboard = {}

    recommendations = detect_chart_candidates(df)

    # ------------------------------------------------------
    # Histogram
    # ------------------------------------------------------
    for column in recommendations["histogram"]:

        dashboard[f"Histogram - {column}"] = create_histogram(
            df,
            column,
        )

    # ------------------------------------------------------
    # Box Plot
    # ------------------------------------------------------
    for column in recommendations["boxplot"]:

        dashboard[f"Box Plot - {column}"] = create_box_plot(
            df,
            column,
        )

    # ------------------------------------------------------
    # Scatter Plot
    # ------------------------------------------------------
    scatter = recommendations["scatter"]

    if len(scatter) == 2:

        dashboard["Scatter Plot"] = create_scatter_plot(
            df,
            scatter[0],
            scatter[1],
        )

    # ------------------------------------------------------
    # Bar Chart
    # ------------------------------------------------------
    if recommendations["bar"] is not None:

        category, numeric = recommendations["bar"]

        dashboard["Bar Chart"] = create_bar_chart(
            df,
            category,
            numeric,
        )

    # ------------------------------------------------------
    # Pie Chart
    # ------------------------------------------------------
    if recommendations["pie"] is not None:

        dashboard["Pie Chart"] = create_pie_chart(
            df,
            recommendations["pie"],
        )

    # ------------------------------------------------------
    # Line Chart
    # ------------------------------------------------------
    if recommendations["line"] is not None:

        date_column, numeric_column = recommendations["line"]

        dashboard["Line Chart"] = create_line_chart(
            df,
            date_column,
            numeric_column,
        )

    # ------------------------------------------------------
    # Heatmap
    # ------------------------------------------------------
    if len(recommendations["heatmap"]) >= 2:

        dashboard["Correlation Heatmap"] = (
            create_correlation_heatmap(df)
        )

    return dashboard
    
    
    