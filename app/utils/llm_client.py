import os
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def analyze_sentiment(posts):
    prompt = "Analyze the following Reddit posts related to a stock. For each post, return its sentiment (Positive, Neutral, or Negative) and a short reason why.\n\n"
    
    for i, post in enumerate(posts):
        prompt += f"Post {i+1}:\nTitle: {post['title']}\nText: {post['selftext']}\n\n"

    prompt += "\nReturn a list of results like:\n[{\"sentiment\": \"Negative\", \"reason\": \"Author is angry about stock performance\"}, ...]\n\n"
    prompt += "IMPORTANT: Use double quotes for all strings and avoid using apostrophes (') in the reason text to prevent syntax errors. Use alternative phrasing like \"the company\" instead of \"the company's\"."

    response = client.chat.completions.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3,
    )

    return response.choices[0].message.content
