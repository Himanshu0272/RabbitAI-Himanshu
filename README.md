# Talking Rabbitt – Conversational Sales Analytics MVP

A Streamlit web application that enables conversational data analysis using Google Gemini API.

## Features

- **CSV File Upload**: Upload and preview your data
- **Data Analysis**: Ask questions about your dataset in natural language
- **AI-Powered Responses**: Get intelligent answers powered by Google Gemini API (gemini-2.5-flash model)
- **Automatic Visualizations**: Generate charts for questions about revenue, sales, regions, trends, and growth
- **Data Preview**: View your uploaded data in an interactive table

## Installation

### Prerequisites
- Python 3.8 or higher
- Google Gemini API key

### Setup

1. Clone or download this project
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Create a `.env` file in the project root:
   ```bash
   GEMINI_API_KEY=your-gemini-api-key-here
   ```

4. Replace `your-gemini-api-key-here` with your actual Gemini API key from [Google Cloud Console](https://console.cloud.google.com/)

## Usage

1. Start the Streamlit app:
   ```bash
   streamlit run app.py
   ```

2. Open your browser to `http://localhost:8501`

3. Upload a CSV file

4. Ask questions about your data (e.g., "What are the sales by region?", "Show revenue trend")

5. Get AI-powered answers with optional visualizations

## Example Questions

- "What are sales by region?" → Bar chart by region
- "Show revenue trend" → Line chart over time
- "Which product sells best?" → Bar chart by product
- "What is the total revenue?" → AI analysis and summary

## Supported Chart Types

- **Bar Charts**: For categorical analysis (region, product, category)
- **Line Charts**: For trends and growth over time

## Project Structure

```
rabbit-mvp/
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
├── .env                   # Environment variables (API keys)
├── sample_sales.csv       # Sample data for testing
├── README.md              # This file
└── .gitignore             # Git ignore rules
```

## Dependencies

- `streamlit` - Web app framework
- `pandas` - Data processing
- `matplotlib` - Data visualization
- `google-generativeai` - Gemini API SDK
- `python-dotenv` - Environment variable management

## Security

⚠️ **Important**: Never commit your `.env` file to version control. The `.gitignore` file is configured to exclude it.

## License

MVP - Development Version

## Support

For issues or questions, please check your:
- Gemini API key is valid
- `.env` file exists and has the correct key
- Dependencies are installed correctly
