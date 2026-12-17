import os
import json
import time
from io import BytesIO

from dotenv import load_dotenv
from google import genai
from pypdf import PdfReader

# Load API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found. Check your .env file.")

client = genai.Client(api_key=api_key)

MODEL_NAME = "gemini-3.5-flash-lite"


# Extract text from PDF resume
def extract_resume_text(uploaded_file):

    pdf_reader = PdfReader(BytesIO(uploaded_file.getvalue()))

    resume_text = ""

    for page in pdf_reader.pages:
        page_text = page.extract_text() or ""
        resume_text += page_text + "\n"

    if not resume_text.strip():
        raise ValueError("No readable text found in this PDF.")

    return resume_text


# Analyze resume using Gemini AI
def analyze_resume(resume_text, job_description):

    prompt = f"""
You are a professional AI career assistant.

Analyze the candidate's resume against the provided job description.

RESUME:
{resume_text}

JOB DESCRIPTION:
{job_description}

Return ONLY valid JSON using exactly this structure:

{{
    "match_score": 0,
    "match_explanation": "Explain the estimated compatibility score.",
    "matching_skills": [
        "Skill supported by resume"
    ],
    "missing_skills": [
        "Skill required by JD but not demonstrated in resume"
    ],
    "resume_suggestions": [
        "Practical improvement suggestion"
    ],
    "improved_summary": "An improved professional summary based strictly on the resume.",
    "interview_questions": [
        {{
            "question": "Interview question",
            "sample_answer": "A suggested answer based on the candidate's actual experience."
        }}
    ]
}}

STRICT RULES:

1. Match score must be an integer between 0 and 100.
2. Never invent qualifications, CGPA, ranks, achievements, skills or work experience.
3. Use only information explicitly supported by the resume.
4. Do not assume a skill just because it is mentioned in the job description.
5. Clearly identify skills that are missing or not demonstrated.
6. Generate exactly 5 relevant interview questions.
7. Every interview question MUST include a meaningful sample answer.
8. Sample answers must be based on the candidate's actual resume.
9. If information is unavailable, explicitly say that the resume does not provide enough information.
10. Do not claim that the candidate has used a technology unless the resume supports it.
11. Keep the professional summary truthful and suitable for the target role.
12. Return valid JSON only. Do not use Markdown code fences.
"""

    for attempt in range(3):

        try:
            response = client.models.generate_content(model=MODEL_NAME, contents=prompt)

            if not response.text:
                raise ValueError("Gemini returned an empty response.")

            result_text = response.text.strip()

            # Remove Markdown code fences if returned
            if result_text.startswith("```"):
                result_text = (
                    result_text.replace("```json", "").replace("```", "").strip()
                )

            # Convert JSON text into Python dictionary
            result = json.loads(result_text)

            if not isinstance(result, dict):
                raise ValueError("Unexpected AI response format.")

            return result

        except json.JSONDecodeError:
            raise ValueError("Gemini returned invalid JSON. Please try again.")

        except Exception as e:

            error_message = str(e)

            if "503" in error_message or "UNAVAILABLE" in error_message:

                if attempt < 2:
                    time.sleep(3 * (attempt + 1))
                    continue

                raise Exception("Gemini is temporarily unavailable. Try again later.")

            raise Exception(f"Gemini API error: {error_message}")

    raise Exception("Unable to complete resume analysis.")
