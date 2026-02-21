# Diet-and-Workout-Recommendation-system-using-openai
Diet and Workout Recommendation system using openai
llm = ChatGoogleGenerativeAI(
    model="models/gemini-2.5-flash",
    temperature=0.2,
    google_api_key=os.getenv("GOOGLE_API_KEY")
)