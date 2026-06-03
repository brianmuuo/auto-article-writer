import requests
import json
import os
from datetime import datetime

# Free LLM options - choose one
def generate_article(topic, keyword):
    # Option A: Grok (xAI) - via their free access if available
    # Option B: Gemini (recommended for free)
    prompt = f"""Write a high-quality, SEO-optimized 1000-1200 word article about "{topic}".
    Primary keyword: "{keyword}"
    Make it engaging, original, and valuable. Use proper headings, bullet points where needed.
    Include meta title and meta description at the top."""

    # Example using Gemini free API (you need to get free API key from Google AI Studio)
    api_key = os.getenv("GEMINI_API_KEY")
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={api_key}"
    
    payload = {
        "contents": [{"parts": [{"text": prompt}]}]
    }
    
    response = requests.post(url, json=payload)
    article = response.json()['candidates'][0]['content']['parts'][0]['text']
    return article

# Save as markdown
if __name__ == "__main__":
    topic = "Your topic here"      # Change this or pull from a list
    keyword = "main keyword"
    article = generate_article(topic, keyword)
    
    with open(f"article_{datetime.now().strftime('%Y%m%d')}.md", "w") as f:
        f.write(article)
