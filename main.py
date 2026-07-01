from fastapi import FastAPI
from pydantic import BaseModel
import google.generativeai as genai
from dotenv import load_dotenv
from fastapi.middleware.cors import CORSMiddleware
import os

load_dotenv()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],           # Allows requests from specified domains
    allow_credentials=True,         # Allows cookies and authentication headers
    allow_methods=["*"],             # Allows all standard HTTP methods (GET, POST, etc.)
    allow_headers=["*"],             # Allows all headers
)

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")

class Request(BaseModel):
    prompt: str
        
@app.post("/generate")
def generate_response(request: Request):
    response = model.generate_content(request.prompt)
    return {
        "response": response.text
    }