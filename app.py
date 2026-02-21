from flask import Flask, render_template, request
from google import genai
import json
import re
import os
from dotenv import load_dotenv  # dotenv import

# Load environment variables from .env file
load_dotenv()

# Get API key from environment variable
api_key = os.getenv("GOOGLE_GENAI_API_KEY")
if not api_key:
    raise ValueError("API key not found! Please set GOOGLE_GENAI_API_KEY in .env file.")

client = genai.Client(api_key=api_key)

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/recommend', methods=['POST'])
def recommend():
    age = request.form.get('age')
    gender = request.form.get('gender')
    weight = request.form.get('weight')
    height = request.form.get('height')
    veg_or_nonveg = request.form.get('veg_or_nonveg')
    disease = request.form.get('disease')
    region = request.form.get('region')
    allergics = request.form.get('allergics')
    foodtype = request.form.get('foodtype')

    prompt = f"""
You are a diet & workout AI. 

User Profile:
- Age: {age}
- Gender: {gender}
- Weight: {weight}
- Height: {height}
- Diet Preference: {veg_or_nonveg}
- Health Conditions: {disease}
- Region: {region}
- Allergies: {allergics}
- Goal: {foodtype}

Return ONLY a valid JSON object with these exact keys (no extra text, no markdown):
"restaurants", "breakfast", "lunch", "dinner", "workouts"
Each key should have a list of strings as value.
"""

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )
        ai_text = response.text
    except Exception as e:
        return render_template('result.html', error=f"API Error: {e}")

    # Clean markdown code blocks if present
    ai_text = re.sub(r'```(?:json)?', '', ai_text).strip()

    json_match = re.findall(r'\{.*\}', ai_text, re.DOTALL)

    if json_match:
        try:
            data = json.loads(json_match[0])
            return render_template(
                'result.html',
                restaurant_names=data.get("restaurants", []),
                breakfast_names=data.get("breakfast", []),
                lunch_names=data.get("lunch", []),
                dinner_names=data.get("dinner", []),
                workout_names=data.get("workouts", [])
            )
        except json.JSONDecodeError:
            return render_template('result.html', error="Invalid AI response format")
    else:
        return render_template('result.html', error="No valid JSON found in AI response.")

if __name__ == '__main__':
    app.run(debug=True)