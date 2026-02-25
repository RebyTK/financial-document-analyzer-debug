import os
from dotenv import load_dotenv
load_dotenv()

from crewai import Agent


MODEL_NAME = os.getenv("MODEL", "gpt-4o-mini")

financial_analyst = Agent(
    role="Senior Financial Analyst",
    goal=(
        "Analyze the supplied financial document and user query to produce evidence-based "
        "investment insights with explicit assumptions and risks."
    ),
    verbose=True,
    memory=False,
    backstory=(
        "You are a conservative equity research analyst. You prioritize factual consistency, "
        "cite specific figures from the provided text, and never invent data or sources."
    ),
    llm=MODEL_NAME,
    max_iter=3,
    allow_delegation=False,
)
