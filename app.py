import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import google.generativeai as genai
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Set page configuration
st.set_page_config(page_title="Talking Rabbitt MVP", layout="wide")

# Configure Gemini with error handling
if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)
else:
    st.error("❌ GEMINI_API_KEY not found in environment variables. Please add it to your .env file.")

def get_dataframe_summary(df):
    """Convert dataframe to a text summary"""
    summary = f"Dataset Overview:\n"
    summary += f"- Total rows: {len(df)}\n"
    summary += f"- Total columns: {len(df.columns)}\n"
    summary += f"- Column names: {', '.join(df.columns)}\n\n"
    summary += f"Data types:\n{df.dtypes.to_string()}\n\n"
    summary += f"Statistical summary:\n{df.describe().to_string()}\n\n"
    summary += f"First few rows:\n{df.head().to_string()}"
    return summary

def ask_gemini(data_summary, user_question):
    """Send data and question to Google Gemini API"""
    if not GEMINI_API_KEY:
        return "Error: Gemini API key is not configured. Please add GEMINI_API_KEY to your .env file."
    
    prompt = f"""You are a data analysis assistant. Based on the following dataset information, please answer the user's question.

{data_summary}

User Question: {user_question}

Please provide a clear, concise answer based on the data provided."""
    
    try:
        model = genai.GenerativeModel("gemini-2.5-flash")
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error analyzing data: {str(e)}"

def detect_visualization_keywords(question):
    """Check if question contains keywords suggesting visualization"""
    keywords = ["revenue", "sales", "region", "product", "trend", "growth", "job", "title", "sex", "gender", "age", "count", "distribution", "by"]
    question_lower = question.lower()
    return any(keyword in question_lower for keyword in keywords)

def generate_visualization(df, user_question):
    """Generate appropriate visualization based on question and data"""
    try:
        question_lower = user_question.lower()
        numeric_cols = df.select_dtypes(include=['number']).columns.tolist()
        categorical_cols = df.select_dtypes(include=['object']).columns.tolist()
        
        if not numeric_cols:
            return None
        
        fig, ax = plt.subplots(figsize=(10, 6))
        
        # Detect chart type based on keywords and available data
        if "region" in question_lower and categorical_cols:
            # Bar chart for region analysis
            region_col = categorical_cols[0]
            value_col = numeric_cols[0]
            if region_col in df.columns and value_col in df.columns:
                df.groupby(region_col)[value_col].sum().plot(kind='bar', ax=ax, color='steelblue')
                ax.set_title(f"{value_col.title()} by {region_col.title()}")
                ax.set_xlabel(region_col.title())
                ax.set_ylabel(value_col.title())
                plt.xticks(rotation=45, ha='right')
                return fig
        
        if ("trend" in question_lower or "time" in question_lower or "over time" in question_lower) and numeric_cols:
            # Line chart for trends
            value_col = numeric_cols[0]
            df[value_col].plot(kind='line', ax=ax, color='green', linewidth=2)
            ax.set_title(f"{value_col.title()} Over Time")
            ax.set_xlabel("Index")
            ax.set_ylabel(value_col.title())
            ax.grid(True, alpha=0.3)
            return fig
        
        if ("sales" in question_lower or "revenue" in question_lower) and categorical_cols:
            # Bar chart for sales/revenue by category
            category_col = categorical_cols[0]
            value_col = numeric_cols[0]
            if category_col in df.columns and value_col in df.columns:
                df.groupby(category_col)[value_col].sum().plot(kind='bar', ax=ax, color='coral')
                ax.set_title(f"{value_col.title()} by {category_col.title()}")
                ax.set_xlabel(category_col.title())
                ax.set_ylabel(value_col.title())
                plt.xticks(rotation=45, ha='right')
                return fig
        
        if "growth" in question_lower and numeric_cols:
            # Line chart for growth trends
            value_col = numeric_cols[0]
            df[value_col].plot(kind='line', ax=ax, color='purple', linewidth=2, marker='o')
            ax.set_title(f"{value_col.title()} Growth")
            ax.set_xlabel("Index")
            ax.set_ylabel(value_col.title())
            ax.grid(True, alpha=0.3)
            return fig
        
        return None
    except Exception as e:
        return None

# Title
st.title("Talking Rabbitt – Conversational Sales Analytics")

st.markdown("---")

# File upload
st.subheader("📤 Upload Your Data")
uploaded_file = st.file_uploader("Upload a CSV file", type=["csv"])

# Load data - either from upload or default file
if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.info(f"✓ Loaded: {uploaded_file.name}")
else:
    # Load default people-1000.csv file
    try:
        df = pd.read_csv('people-1000.csv')
        st.info("✓ Loaded default dataset: people-1000.csv (1000 records)")
    except FileNotFoundError:
        st.warning("⚠️ Default file 'people-1000.csv' not found. Please upload a CSV file.")
        df = None

# Only show analysis if dataframe is loaded
if df is not None:
    
    # Show data preview
    st.subheader("Data Preview")
    st.dataframe(df, use_container_width=True)
    
    # Text input for questions
    st.subheader("Ask a Question")
    user_question = st.text_input("What would you like to know about this data?")
    
    # Ask Rabbitt button
    if st.button("Ask Rabbitt"):
        if user_question:
            with st.spinner("Analyzing data..."):
                # Convert dataframe to text summary
                data_summary = get_dataframe_summary(df)
                
                # Get answer from Gemini
                answer = ask_gemini(data_summary, user_question)
                
                # Display the answer
                st.subheader("Answer")
                st.write(answer)
                
                # Generate visualization if keywords detected
                if detect_visualization_keywords(user_question):
                    st.subheader("Visualization")
                    chart = generate_visualization(df, user_question)
                    if chart:
                        st.pyplot(chart)
                        plt.close(chart)
        else:
            st.warning("Please enter a question first.")
