
# ──────────────────────────────────────────────────────────────
# main FastAPI file (example: main.py or app/main.py)
# ──────────────────────────────────────────────────────────────

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
from logging import basicConfig, getLogger, INFO

basicConfig(level=INFO)
logger = getLogger(__name__)


# Assuming these are your actual import paths
from app.schemas.chat_schema import ChatRequest
from app.agents.both_agent import both_agent
from app.llm.llm_provider import LLMProvider

load_dotenv()

app = FastAPI(title="AI Chat Backend")

# Initialize LLM router once at startup
llm = LLMProvider()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "AI Backend Running", "providers": llm.providers}

@app.post("/ask")
async def ask(data: ChatRequest):
    # Step 1: Try local/custom agents first
    try:
        agent_result = both_agent(data.question)
        if agent_result and agent_result.strip():
            return {"answer": agent_result.strip(), "source": "agent"}
    except Exception as e:
        logger.error(f"Agent failed: {e}")

    # Step 2: Fall back to LLM router
    answer = llm.ask(data.question)
    return {"answer": answer, "source": "llm"}