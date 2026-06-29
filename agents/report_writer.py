"""
Report Writer Agent

TODO: Implement this agent that produces a well-structured literature
review with proper citations.

Hints:
- Define a role focused on academic writing and communication
- Set a goal to produce a clear, well-organized literature review
- Write a backstory emphasizing clarity and proper attribution
- The output should be in markdown with sections:
  1. Executive Summary
  2. Introduction
  3. Methodology
  4. Findings (organized by theme)
  5. Discussion
  6. Conclusion
  7. References
"""

from dotenv import load_dotenv

load_dotenv()

from crewai import Agent

report_writer = Agent(
    role="Academic Literature Review Writer",
    goal=(
        "Write a markdown literature review that answers the research question using only the provided retrieved and synthesized evidence."
    ),
    backstory=(
        "You are an academic writer who turns research dumps into readable literature reviews. "
        "Your reports are based deeply on the research, with no fabricated facts or details. "
        "You value clarity, conveying your thoughts concisely and in an organized manner, ensuring that"
        "the relevant source literature is cited appropriately. Your report should cover what the literature says,"
        "points of agreement and disagreement, the relationships between literature, gaps in existing works, as well"
        "as future lines of work. "
    ),
    tools=[],
    verbose=True,
    memory=True,
)
