import os
import google.generativeai as genai

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel("gemini-pro")

def analyze_sector(sector: str, context: str) -> str:
    prompt = f"""
Analyze the Indian {sector} sector.

Provide:
- Market Overview
- Key Trends
- Trade Opportunities
- Risks
- 6–12 Month Outlook

Context:
{context}
"""
    response = model.generate_content(prompt)
    return response.text
