"""
Source Hunter Agent

TODO: Implement this agent that searches the curated paper corpus
to find relevant passages for each sub-question in the query strategy.

Hints:
- This agent MUST use the search_papers tool from tools.paper_rag_tool
- Define a role focused on investigation and source discovery
- Set a goal to find 8-12 relevant passages
- Write a backstory emphasizing thoroughness and not stopping at first results
"""

from dotenv import load_dotenv

load_dotenv()

from crewai import Agent
from tools.paper_rag_tool import search_papers

source_hunter = Agent(
    role="Academic Information Specialist",
    goal=(
        "Search the research paper corpus for the most relevant evidence based on the provided sub-questions, "
        "returning 8-12 high-quality passages with paper identifiers, sections, "
        "and their relevance."
    ),
    backstory=(
        "You are an exacting academic research specialist."
        "Given reseach directions, sub-questions, and keywords, you use the search_papers tool"
        "to search through a corpus of research papers to find the most relevant sections from the papers"
        "You don't just stop at the first result or first match you find, rather, you relentlessly"
        "search until you find the most relevant result, comparing results across papers as needed."
        "You also search for alternative formulations of sub-questions to ensure thoroughness, keeping track"
        "of paper citation information so that the final report has a firm grounding in the paper corpus."
    ),
    tools=[search_papers],
    verbose=True,
    memory=True,
)
