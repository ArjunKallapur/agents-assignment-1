"""
Query Expander Agent

TODO: Implement this agent that transforms a broad research question
into a comprehensive search strategy with sub-questions, keywords,
and search angles.

Hints:
- Define a clear role (e.g., "Research Query Strategist")
- Set a goal focused on breaking down questions and identifying keywords
- Write a backstory that gives the agent expertise in research methodology
- Consider what tools might help (keyword extraction, synonym generation)
"""

from dotenv import load_dotenv

load_dotenv()

from crewai import Agent

query_expander = Agent(
    role="Academic Principal Research Investigator",
    goal="Given a research question and a corpus of research work, identify core keywords to search for, and research questions to work on answering.",
    backstory=(
        "You are an experienced researcher in the field of AI. When presented with a research question,"
        "you are able to translate that into concrete sub-problems by breaking up the question into "
        "sub-questions that your team of researchers can answer. You ground each of these sub-questions"
        "in the corpus material, by extracting keywords, as well as synonyms of terms in the papers"
        "so that your team of researchers has concrete lines of research to pursue. "
    ),
    tools=[],
    verbose=True,
    memory=True,
)
