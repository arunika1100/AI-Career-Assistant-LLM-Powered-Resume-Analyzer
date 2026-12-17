
# AI Career Assistant 🚀

## Live Demo

[Open AI Career Assistant](https://ai-career-assistant-llm-powered-resume-analyzer-2kvttcobw8xnel.streamlit.app/)

An AI-powered Resume Analyzer built using Python, Streamlit, and Google Gemini API.

## Features

## Features

- Upload resume in PDF format.
- Extract resume text using PyPDF.
- Analyze resume against a Job Description using Gemini AI.
- Generate an estimated Resume Match Score.
- Identify matching and missing skills.
- Generate resume improvement suggestions.
- Create an improved professional summary.
- Generate 5 interview questions with suggested answers.
- Download structured analysis as a JSON report.
- Input validation and error handling.

## Tech Stack

- Python
- Streamlit
- Google Gemini API
- Google Gen AI SDK
- PyPDF
- JSON
- Python-dotenv

## How to Run Locally

1. Clone this repository.

2. Install the required dependencies:

   pip install -r requirements.txt

3. Create a `.env` file in the project folder.

4. Add your Gemini API key:

   GEMINI_API_KEY=your_api_key_here

5. Run the application:

   streamlit run app.py

## Project Purpose

The goal of this project is to help job seekers evaluate their resume against job descriptions, identify skill gaps, improve their professional profile, and prepare for interviews using Generative AI.
