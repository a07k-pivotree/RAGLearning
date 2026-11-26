from dotenv import load_dotenv
from google import genai
from pydantic import BaseModel, Field

# Load GEMINI_API_KEY from the .env file in this folder
load_dotenv()

MODEL = "gemini-3.5-flash-lite"

# 1. Initialize client (automatically reads GEMINI_API_KEY from environment)
client = genai.Client()

# -------------------------------------------------------------
# TASK 2: Make one standard API call and print the response
# -------------------------------------------------------------
print("=== Task 2: Standard Text Call ===")
response_text = client.models.generate_content(
    model=MODEL,
    contents="Explain what an API is in one concise sentence.",
)
print(response_text.text)
print("-" * 50)

# -------------------------------------------------------------
# TASK 3: JSON output + Pydantic validation
# -------------------------------------------------------------
print("\n=== Task 3: Structured JSON with Pydantic ===")


# Define your data schema
class MovieReview(BaseModel):
    title: str = Field(description="Title of the movie")
    release_year: int = Field(description="Year of release")
    genre: list[str] = Field(description="Genres associated with the movie")
    rating_out_of_10: float = Field(description="Rating from 1.0 to 10.0")
    one_sentence_verdict: str = Field(description="Brief critical review")


# Make the call requesting JSON constrained to the schema
response_json = client.models.generate_content(
    model=MODEL,
    contents="Provide a quick review of the movie 'Inception'.",
    config={
        "response_mime_type": "application/json",
        "response_schema": MovieReview,
    },
)

# Raw string output from the LLM
raw_text = response_json.text
print("Raw API Response string:")
print(raw_text)

# Validate & parse using Pydantic
validated_review: MovieReview = MovieReview.model_validate_json(raw_text)

print("\nPydantic Validation Successful!")
print(f"Title: {validated_review.title}")
print(f"Year: {validated_review.release_year}")
print(f"Genres: {', '.join(validated_review.genre)}")
print(f"Rating: {validated_review.rating_out_of_10}/10")
print(f"Verdict: {validated_review.one_sentence_verdict}")
