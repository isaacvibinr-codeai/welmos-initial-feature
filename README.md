# AI Competitive Intelligence Engine for D2C Brands

This project is an MVP web application designed to provide actionable marketing insights for D2C brands by analyzing competitor ad data. The app uses AI to classify ads, detect patterns, and generate strategic intelligence summaries.

## Problem Statement
D2C brands need actionable insights from competitor advertising data to refine their marketing strategies. This app provides a strategic intelligence layer to analyze and summarize competitor ad data.

## Solution Explanation
The app accepts competitor ad inputs, classifies them into strategic categories using AI, detects patterns, and generates actionable marketing intelligence summaries. It helps marketing managers identify strategic shifts and refine their campaigns.

## How It Works
1. **Input Section**: Users submit competitor ad data (ad copy, creative type, etc.).
2. **AI Classification**: Ads are classified into funnel stages, creative types, messaging angles, and offer strategies using OpenAI API.
3. **Intelligence Layer**: The app calculates distributions, detects patterns, and identifies dominant strategies.
4. **Strategic Summary**: Aggregated data is used to generate a strategic intelligence summary for marketing managers.
5. **Visualizations**: Charts and metrics provide a clear overview of the insights.

## Project Structure

- `app.py`: Main application file.
- `requirements.txt`: Dependencies for the project.
- `README.md`: Documentation for the project.

## How to Run

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the application:
   ```bash
   streamlit run app.py
   ```

## Demo Explanation
- Submit at least 10 ads to unlock the intelligence layer and strategic summary.
- View classified ads, distributions, and visualizations.
- Read the strategic summary for actionable insights.

## Features

- Accepts competitor ad inputs (ad copy, creative description, etc.).
- Classifies ads into strategic marketing categories using OpenAI API.
- Detects patterns across ads and generates actionable insights.
- Provides visualizations and strategic summaries for marketing managers.