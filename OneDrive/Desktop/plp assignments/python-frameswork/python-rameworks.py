# Step 1: Setup and Data Loading
import sys
import warnings
from datetime import datetime
import streamlit as st
from wordcloud import WordCloud
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
pip install pandas matplotlib seaborn streamlit wordcloud

# Create a Python script cord19_analysis.py:
warnings.filterwarnings('ignore')

# Set up the page
st.set_page_config(page_title="CORD-19 Analysis", layout="wide")
st.title("COVID-19 Research Papers Analysis")


# Step 2: Data Loading and Basic Exploration
@st.cache_data
def load_data():
    try:
        # Load the metadata file
        df = pd.read_csv('metadata.csv', low_memory=False)
        return df
    except FileNotFoundError:
        st.error(
            "File 'metadata.csv' not found. Please make sure it's in the same directory.")
        return None


# Load the data
df = load_data()

if df is not None:
    st.sidebar.header("Data Overview")
    st.sidebar.write(f"Total papers: {len(df):,}")
    st.sidebar.write(f"Columns: {', '.join(df.columns)}")

    # Display basic info
    st.header("Dataset Overview")
    st.write("First 5 rows:")
    st.dataframe(df.head())

    st.write("Basic statistics:")
    st.dataframe(df.describe())

    # Step 3: Data Cleaning

    def clean_data(df):
        # Handle missing values
    df_clean = df.copy()

    # Convert publication date to datetime
    df_clean['publish_time'] = pd.to_datetime(
        df_clean['publish_time'], errors='coerce')

    # Extract year from publication date
    df_clean['year'] = df_clean['publish_time'].dt.year

    # Fill missing abstracts with empty string
    df_clean['abstract'] = df_clean['abstract'].fillna('')

    # Remove rows with missing titles
    df_clean = df_clean.dropna(subset=['title'])

    return df_clean

if df is not None:
    df_clean = clean_data(df)

    st.header("Data Cleaning Results")
    st.write(f"Papers after cleaning: {len(df_clean):,}")
    st.write(f"Missing values per column:")
    missing_data = df_clean.isnull().sum()
    st.dataframe(missing_data[missing_data > 0])


# Step 4: Create Data Visualization
def create_visualizations(df):
    # Create tabs for different visualizations
    tab1, tab2, tab3, tab4 = st.tabs([
        "Publication Trends",
        "Top Journals",
        "Word Cloud",
        "Source Distribution"
    ])

    with tab1:
        st.subheader("Publication Trends Over Time")
        yearly_counts = df['year'].value_counts().sort_index()
        fig, ax = plt.subplots(figsize=(10, 6))
        yearly_counts.plot(kind='bar', ax=ax, color='skyblue')
        ax.set_xlabel('Year')
        ax.set_ylabel('Number of Papers')
        ax.set_title('Publications per Year')
        plt.xticks(rotation=45)
        st.pyplot(fig)

    with tab2:
        st.subheader("Top 10 Journals")
        top_journals = df['journal'].value_counts().head(10)
        fig, ax = plt.subplots(figsize=(10, 6))
        top_journals.plot(kind='barh', ax=ax, color='lightgreen')
        ax.set_xlabel('Number of Papers')
        ax.set_title('Top 10 Journals by Publication Count')
        st.pyplot(fig)

    with tab3:
        st.subheader("Word Cloud of Abstracts")
        text = ' '.join(df['abstract'].dropna().astype(str))
        wordcloud = WordCloud(width=800, height=400,
                              background_color='white').generate(text)
        fig, ax = plt.subplots(figsize=(10, 6))
        ax.imshow(wordcloud, interpolation='bilinear')
        ax.axis('off')
        ax.set_title('Most Common Words in Abstracts')
        st.pyplot(fig)

    with tab4:
        st.subheader("Paper Sources Distribution")
        source_counts = df['source_x'].value_counts().head(8)
        fig, ax = plt.subplots(figsize=(8, 8))
        ax.pie(source_counts.values, labels=source_counts.index, autopct='%1.1f%%')
        ax.set_title('Distribution of Papers by Source')
        st.pyplot(fig)


if df is not None:
    st.header("Data Visualizations")
    create_visualizations(df_clean)

    # Step 5: Interactive Features
    if df is not None:
    st.header("Interactive Exploration")

    # Search functionality
    search_term = st.text_input("Search papers by title or abstract:")

    if search_term:
        mask = (df_clean['title'].str.contains(search_term, case=False, na=False) |
                df_clean['abstract'].str.contains(search_term, case=False, na=False))
        filtered_df = df_clean[mask]
        st.write(f"Found {len(filtered_df)} papers matching '{search_term}'")
        st.dataframe(
            filtered_df[['title', 'journal', 'publish_time']].head(10))

    # Filter by year
    min_year = int(df_clean['year'].min())
    max_year = int(df_clean['year'].max())
    selected_years = st.slider(
        "Select publication years:",
        min_value=min_year,
        max_value=max_year,
        value=(2020, max_year)
    )

    year_filtered = df_clean[(df_clean['year'] >= selected_years[0]) &
                             (df_clean['year'] <= selected_years[1])]
    st.write(
        f"Papers published between {selected_years[0]} and {selected_years[1]}: {len(year_filtered):,}")

    # Step 6: Run the Application
    import subprocess


def install_requirements():
    requirements = ['pandas', 'matplotlib',
                    'seaborn', 'streamlit', 'wordcloud']
    for package in requirements:
        subprocess.check_call(
            [sys.executable, "-m", "pip", "install", package])


if __name__ == "__main__":
    install_requirements()
    import streamlit as st
    st.write("Running the CORD-19 analysis app...")

    # To run the application:

bash
streamlit run cord19_analysis.py
