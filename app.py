import streamlit as st

from utils.loader import load_dataset

from utils.analysis import (
    analyze_dataset,
    get_column_names,
    get_column_types,
    get_missing_values,
    duplicate_counts,
    memory_usage,
)

from utils.cleaner import (
    clean_dataset,
    generate_cleaning_report,
    save_dataset,
)

from utils.charts import generate_dashboard

from utils.ai_insights import (
    test_connection,
    generate_ai_insights,
)

from utils.chart_ai import generate_chart_insights

from utils.chat_ai import generate_chat_response


# ==========================================================
# Insight Data Assistant
# AI Business Intelligence Copilot
# Phase 6.4 - Conversational Data Assistant
# ==========================================================


# ==========================================================
# PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="Insight Data Assistant",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed",
)
# ----------------------------------------------------------
# Custom CSS
# ----------------------------------------------------------

st.markdown("""
<style>

/* =========================================================
   GLOBAL
========================================================= */

.stApp {
    background-color: #f8fafc;
}

.block-container {
    max-width: 1200px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* Main text */
body,
p,
label,
.stMarkdown,
.stText {
    color: #1f2937 !important;
}

/* Headings */
h1, h2, h3, h4 {
    color: #111827 !important;
    font-weight: 700;
}


/* =========================================================
   SELECT BOXES - FIX WHITE TEXT
========================================================= */

/* Select box itself */
div[data-baseweb="select"] > div {
    background-color: #ffffff !important;
    border: 1px solid #cbd5e1 !important;
    border-radius: 12px !important;
}

/* Selected value */
div[data-baseweb="select"] div {
    color: #111827 !important;
}

/* Selected text */
div[data-baseweb="select"] input {
    color: #111827 !important;
}

/* Placeholder */
div[data-baseweb="select"] input::placeholder {
    color: #6b7280 !important;
}

/* Dropdown menu */
div[data-baseweb="popover"] {
    background-color: #ffffff !important;
}

/* Dropdown list */
div[role="listbox"] {
    background-color: #ffffff !important;
    border: 1px solid #d1d5db !important;
    border-radius: 10px !important;
}

/* Dropdown OPTIONS - THIS FIXES YOUR SCREENSHOT */
div[role="option"] {
    background-color: #ffffff !important;
    color: #111827 !important;
    padding: 12px 16px !important;
}

/* Dropdown option text */
div[role="option"] * {
    color: #111827 !important;
}

/* Hover option */
div[role="option"]:hover {
    background-color: #f1f5f9 !important;
    color: #111827 !important;
}

/* Selected option */
div[role="option"][aria-selected="true"] {
    background-color: #e0e7ff !important;
    color: #111827 !important;
}


/* =========================================================
   FILE UPLOADER
========================================================= */

[data-testid="stFileUploader"] {
    background-color: #ffffff !important;
    border: 1px solid #cbd5e1 !important;
    border-radius: 14px !important;
    padding: 18px !important;
}

/* Drag & drop area */
[data-testid="stFileUploaderDropzone"] {
    background-color: #f8fafc !important;
    border: 2px dashed #94a3b8 !important;
    border-radius: 12px !important;
}

/* Drag/drop text */
[data-testid="stFileUploaderDropzone"] * {
    color: #1f2937 !important;
}

/* Browse button */
[data-testid="stFileUploaderDropzone"] button {
    background-color: #ffffff !important;
    color: #1f2937 !important;
    border: 1px solid #94a3b8 !important;
    border-radius: 10px !important;
}

[data-testid="stFileUploaderDropzone"] button:hover {
    background-color: #f1f5f9 !important;
}


/* =========================================================
   BUTTONS
========================================================= */

.stButton > button {
    width: 100%;
    background-color: #ffffff !important;
    color: #111827 !important;
    border: 1px solid #cbd5e1 !important;
    border-radius: 10px !important;
    padding: 10px 18px !important;
    font-weight: 600 !important;
}

.stButton > button:hover {
    background-color: #f1f5f9 !important;
    color: #111827 !important;
    border-color: #6366f1 !important;
}


/* =========================================================
   METRIC CARDS
========================================================= */

[data-testid="stMetric"] {
    background-color: #ffffff !important;
    border: 1px solid #e5e7eb !important;
    border-radius: 14px !important;
    padding: 20px !important;
}

[data-testid="stMetricLabel"] {
    color: #6b7280 !important;
}

[data-testid="stMetricValue"] {
    color: #111827 !important;
}


/* =========================================================
   ALERTS
========================================================= */

[data-testid="stAlert"] {
    border-radius: 12px !important;
}


/* =========================================================
   DATAFRAME
========================================================= */

[data-testid="stDataFrame"] {
    border-radius: 12px !important;
    overflow: hidden !important;
}


/* =========================================================
   EXPANDERS
========================================================= */

[data-testid="stExpander"] {
    background-color: #ffffff !important;
    border: 1px solid #e5e7eb !important;
    border-radius: 12px !important;
}


/* =========================================================
   DOWNLOAD BUTTON
========================================================= */

.stDownloadButton > button {
    width: 100%;
    background-color: #ffffff !important;
    color: #111827 !important;
    border: 1px solid #cbd5e1 !important;
    border-radius: 10px !important;
}


/* =========================================================
   PLOTLY
========================================================= */

[data-testid="stPlotlyChart"] {
    background-color: #ffffff !important;
    border: 1px solid #e5e7eb !important;
    border-radius: 14px !important;
    padding: 8px !important;
}


/* =========================================================
   DIVIDERS
========================================================= */

hr {
    border: none !important;
    border-top: 1px solid #e5e7eb !important;
    margin: 2rem 0 !important;
}


/* =========================================================
   HIDE STREAMLIT DEFAULT MENU
========================================================= */

#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# ==========================================================
# HEADER
# ==========================================================

st.title("📊 Insight Data Assistant")

st.caption(
    "AI-powered business intelligence copilot for automated "
    "data analysis, visualization, and insights."
)

st.markdown(
    """
Welcome to **Insight Data Assistant**.

Upload a **CSV, Excel, or JSON dataset** to begin your analysis.

### Current Features

- 📂 Upload CSV / Excel / JSON datasets
- 📊 Automatic dataset profiling
- 🧹 Automatic data cleaning
- 📈 Interactive dashboards
- 📋 Dataset preview
- 📝 Column information
- ⚠ Missing value detection
- 🔁 Duplicate row detection
- 💾 Memory usage analysis
- 🤖 AI-generated business insights
- 📊 AI-powered chart interpretation
- 💬 Chat with your data
"""
)


st.divider()


# ==========================================================
# SUPPORTED FILE FORMATS
# ==========================================================

st.subheader("📂 Supported File Formats")

col1, col2 = st.columns(2)

supported_formats = [
    "CSV (.csv)",
    "Excel (.xlsx)",
    "JSON (.json)"
]



with col1:
    for file in supported_formats:
        st.markdown(
            f"""
            <div class="file-card supported-card">
                <span class="file-icon">✅</span>
                <span class="file-text">{file}</span>
            </div>
            """,
            unsafe_allow_html=True
        )


st.divider()


# ==========================================================
# DATASET UPLOAD
# ==========================================================

st.subheader("📤 Upload Dataset")

uploaded_file = st.file_uploader(
    "Choose a dataset",
    type=["csv", "xlsx", "json"],
    help="Supported formats: CSV, Excel (.xlsx), JSON (.json)",
)


# ==========================================================
# DATASET PROCESSING
# ==========================================================

if uploaded_file is None:

    st.info(
        "Please upload a CSV, Excel, or JSON dataset to begin."
    )

else:

    st.success(
        f"Dataset Uploaded Successfully: {uploaded_file.name}"
    )

    df = load_dataset(uploaded_file)

    if df is not None:

        # ==================================================
        # DATASET ANALYSIS
        # ==================================================

        rows, columns = analyze_dataset(df)

        column_names = get_column_names(df)

        column_types = get_column_types(df)

        missing_values = get_missing_values(df)

        duplicate_rows = duplicate_counts(df)

        memory = memory_usage(df)


        # ==================================================
        # DATASET OVERVIEW
        # ==================================================

        st.divider()

        st.subheader("📊 Dataset Overview")

        col1, col2, col3 = st.columns(3)

        col1.metric("Rows", rows)

        col2.metric("Columns", columns)

        col3.metric("Memory (MB)", memory)


        # ==================================================
        # DATASET PREVIEW
        # ==================================================

        st.subheader("📋 Dataset Preview")

        st.dataframe(
            df.head(10),
            use_container_width=True,
        )


        # ==================================================
        # COLUMN NAMES
        # ==================================================

        st.subheader("📋 Column Names")

        st.write(column_names)


        # ==================================================
        # COLUMN DATA TYPES
        # ==================================================

        st.subheader("📝 Column Data Types")

        st.dataframe(
            column_types.rename("Data Type"),
            use_container_width=True,
        )


        # ==================================================
        # MISSING VALUES
        # ==================================================

        st.subheader("⚠ Missing Values")

        st.dataframe(
            missing_values.rename("Missing Values"),
            use_container_width=True,
        )


        # ==================================================
        # DUPLICATE ROWS
        # ==================================================

        st.subheader("🔁 Duplicate Rows")

        st.metric(
            "Duplicate Rows Found",
            duplicate_rows,
        )


        # ==================================================
        # DATA CLEANING
        # ==================================================

        st.divider()

        st.subheader("🧹 Data Cleaning")

        numeric_method = st.selectbox(
            "Numeric Missing Value Strategy",
            ["mean", "median"],
        )

        if st.button("🧹 Clean Dataset"):

            cleaned_df = clean_dataset(
                df,
                numeric_method=numeric_method,
            )

            report = generate_cleaning_report(
                df,
                cleaned_df,
            )

            st.success(
                "Dataset cleaned successfully."
            )

            st.subheader("📋 Cleaning Report")

            st.json(report)

            st.subheader(
                "✅ Cleaned Dataset Preview"
            )

            st.dataframe(
                cleaned_df.head(10),
                use_container_width=True,
            )

            cleaned_filename = (
                uploaded_file.name.split(".")[0]
                + "_cleaned.csv"
            )

            save_dataset(
                cleaned_df,
                cleaned_filename,
            )

            st.download_button(
                label="⬇ Download Cleaned Dataset",
                data=cleaned_df.to_csv(index=False),
                file_name=cleaned_filename,
                mime="text/csv",
            )

            dashboard_df = cleaned_df

            st.success(
                "Dashboard generated from cleaned dataset."
            )

        else:

            dashboard_df = df

            st.info(
                "Dashboard generated from original dataset."
            )


        # ==================================================
        # INTERACTIVE DASHBOARD
        # ==================================================

        st.divider()

        st.subheader("📈 Interactive Dashboard")

        try:

            dashboard = generate_dashboard(
                dashboard_df
            )

            for title, figure in dashboard.items():

                st.subheader(title)

                st.plotly_chart(
                    figure,
                    use_container_width=True,
                )

        except Exception as e:

            st.error(
                "Dashboard generation failed."
            )

            with st.expander(
                "Technical Details"
            ):

                st.code(str(e))


        # ==================================================
        # PHASE 6.3
        # AI CHART INSIGHTS
        # ==================================================

        st.divider()

        st.subheader(
            "🤖 AI Chart Insights"
        )

        st.caption(
            "Select a chart configuration and let Gemini "
            "interpret the data."
        )


        chart_type = st.selectbox(
            "📊 Select Chart Type",
            [
                "Bar Chart",
                "Line Chart",
                "Scatter Plot",
                "Pie Chart",
            ],
        )


        x_column = st.selectbox(
            "📌 Select X-axis Column",
            list(dashboard_df.columns),
        )


        y_column = st.selectbox(
            "📌 Select Y-axis Column",
            ["None"] + list(dashboard_df.columns),
        )


        if st.button(
            "🔍 Analyze Chart with Gemini"
        ):

            with st.spinner(
                "Gemini is interpreting your chart..."
            ):

                try:

                    selected_y = (
                        None
                        if y_column == "None"
                        else y_column
                    )

                    chart_insights = generate_chart_insights(
                        chart_type=chart_type,
                        df=dashboard_df,
                        x_column=x_column,
                        y_column=selected_y,
                    )

                    st.success(
                        "Chart Analysis Generated!"
                    )

                    st.subheader(
                        "🧠 Gemini Chart Interpretation"
                    )

                    st.markdown(
                        chart_insights
                    )

                except Exception as e:

                    st.error(
                        "Chart analysis failed."
                    )

                    with st.expander(
                        "Technical Details"
                    ):

                        st.code(str(e))


        # ==================================================
        # GEMINI CONNECTION TEST
        # ==================================================

        st.divider()

        st.subheader(
            "🤖 Gemini AI Connection"
        )

        if st.button(
            "🔌 Test Gemini API"
        ):

            try:

                response = test_connection()

                st.success(
                    "Gemini Connected Successfully!"
                )

                st.write(response)

            except Exception as e:

                st.error(
                    "Gemini Connection Failed"
                )

                with st.expander(
                    "Technical Details"
                ):

                    st.code(str(e))


        # ==================================================
        # AI BUSINESS INSIGHTS
        # ==================================================

        st.divider()

        st.subheader(
            "🤖 AI Business Insights"
        )

        if st.button(
            "🚀 Generate AI Insights"
        ):

            with st.spinner(
                "Gemini is analyzing your dataset..."
            ):

                try:

                    insights = generate_ai_insights(
                        dashboard_df
                    )

                    st.success(
                        "AI Insights Generated Successfully!"
                    )

                    st.subheader(
                        "📊 AI Analysis Report"
                    )

                    st.markdown(
                        insights
                    )

                except Exception as e:

                    st.error(
                        "Failed to generate AI insights."
                    )

                    with st.expander(
                        "Technical Details"
                    ):

                        st.code(str(e))


        # ==================================================
        # PHASE 6.4
        # CHAT WITH YOUR DATA
        # ==================================================

        st.divider()

        st.subheader(
            "💬 Chat with InsightPilot AI"
        )

        st.caption(
            "Ask questions about your uploaded dataset, "
            "charts, trends, or business performance."
        )


        # Initialize chat history

        if "chat_messages" not in st.session_state:

            st.session_state.chat_messages = []


        # Display previous messages

        for message in st.session_state.chat_messages:

            with st.chat_message(
                message["role"]
            ):

                st.markdown(
                    message["content"]
                )


        # User input

        user_question = st.chat_input(
            "Ask something about your dataset..."
        )


        if user_question:

            # ------------------------------------------
            # USER MESSAGE
            # ------------------------------------------

            with st.chat_message("user"):

                st.markdown(
                    user_question
                )


            st.session_state.chat_messages.append(
                {
                    "role": "user",
                    "content": user_question,
                }
            )


            # ------------------------------------------
            # AI RESPONSE
            # ------------------------------------------

            with st.chat_message("assistant"):

                with st.spinner(
                    "InsightPilot AI is thinking..."
                ):

                    try:

                        response = generate_chat_response(
                            dashboard_df,
                            user_question,
                        )

                        st.markdown(
                            response
                        )


                        st.session_state.chat_messages.append(
                            {
                                "role": "assistant",
                                "content": response,
                            }
                        )


                    except Exception as e:

                        st.error(
                            "Failed to generate AI response."
                        )

                        with st.expander(
                            "Technical Details"
                        ):

                            st.code(
                                str(e)
                            )


    else:

        st.error(
            "Failed to load the dataset. "
            "Please upload a valid CSV, Excel, or JSON file."
        )


# ==========================================================
# FOOTER
# ==========================================================

st.divider()

st.caption(
    "InsightPilot AI | Phase 6.4 : Conversational Data Assistant"
)
