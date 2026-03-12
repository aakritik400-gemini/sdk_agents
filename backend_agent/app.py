import os
from groq import Groq
from fastapi import FastAPI
from pydantic import BaseModel
from dotenv import load_dotenv
from fastapi.middleware.cors import CORSMiddleware

# load environment variables
load_dotenv()

# create Groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

app = FastAPI()

# enable CORS for React
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# tool function
def cs_fun_fact():
    return "The first computer bug was an actual moth found inside a Harvard Mark II computer in 1947."


# request model
class Question(BaseModel):
    question: str


@app.post("/ask")
def ask_agent(data: Question):

    prompt = f"""
You are a Computer Science Tutor.

Explain computer science topics clearly and simply.

You can explain:
- Data Structures
- Algorithms
- Operating Systems
- Databases
- Networking
- Programming concepts

If helpful include this fun fact:
{cs_fun_fact()}

Question:
{data.question}
"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    answer = response.choices[0].message.content

    return {"answer": answer}