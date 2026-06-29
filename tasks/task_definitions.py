"""
Task Definitions for Research Crew

TODO: Define the four sequential tasks:
1. Query Expansion - Break down the research question
2. Source Hunting - Search the paper corpus
3. Synthesis - Analyze and synthesize findings
4. Report Writing - Generate the literature review

Each task should:
- Have a clear description telling the agent what to do
- Specify the agent responsible
- Define expected_output format
- Use context parameter to pass information between tasks
"""

from agents import query_expander, report_writer, source_hunter, synthesizer
from crewai import Task


def create_research_tasks(research_question: str) -> list[Task]:
    """
    Create the task pipeline for a research question.

    Args:
        research_question: The user's research question

    Returns:
        List of 4 tasks in execution order

    TODO: Implement the four tasks below
    """

    expand_task = Task(
        description=(
            "Create a research strategy to do a literature review for the following research "
            f"question:\n\nQUESTION: {research_question}\n\n"
            "Break the question into focused sub-questions. Identify core concepts,"
            "keywords, synonyms, related technical terms, and likely paper categories"
            "from the corpus. Specify multiple research angles. "
            "Include several concrete search queries that subsequent "
            "agents can run against the paper RAG tool."
        ),
        agent=query_expander,
        expected_output=(
            "A research strategy that contains: \n"
            "1. Specific sub-questions that your team of researchers can answer\n"
            "2. Multiple search approaches that your team can use\n"
            "3. Keywords for important concepts that should be searched for, as well as alternate synonyms for them"
        ),
    )

    search_task = Task(
        description=(
            "Use the provided search strategy to search the research "
            "paper corpus. Run multiple searches with the search_papers tool, "
            "using different sub-questions and keyword combinations. Select the most "
            "useful evidence for answering the original research question, not just "
            "the first results returned."
        ),
        agent=source_hunter,
        context=[expand_task],
        expected_output=(
            "A report containing 8-12 relevant passages. For each passage, "
            "include the paper citation information when available, section, "
            "the quoted or closely paraphrased passage, and a one-sentence "
            "note explaining how it helps answer the research question."
        ),
    )

    synthesis_task = Task(
        description=(
            "Analyze the query strategy and source report to synthesize the literature. "
            "Group the evidence into major themes, identify where papers agree, where "
            "they emphasize different approaches or assumptions, and where important "
            "gaps remain. Identify future lines of work as well, if applicable. Keep citations attached to claims. "
        ),
        agent=synthesizer,
        context=[expand_task, search_task],
        expected_output=(
            "A synthesis memo with:\n"
            "1. The main themes across the papers\n"
            "2. Points of consensus in the literature\n"
            "3. Points of disagreement in the literature\n"
            "4. Gaps in current research, and scope for future work\n"
            "5. Conclusions based on your findings\n"
            "Remember that the goal is to synthesize, not sumamrize. "
        ),
    )

    report_task = Task(
        description=(
            "Write the final literature review in markdown for this research question:\n\n"
            f"QUESTION: {research_question}\n\n"
            "Use the query strategy, retrieved source dossier, and synthesis memo as "
            "your only evidence base. Prioritize clarity, and ensure that claims are cited"
            "appropriately. Organize your findings based on the theme. "
        ),
        agent=report_writer,
        context=[expand_task, search_task, synthesis_task],
        expected_output=(
            "A polished markdown literature review with these sections:\n"
            "1. Executive Summary\n"
            "2. Introduction\n"
            "3. Methodology\n"
            "4. Findings organized by theme\n"
            "5. Discussion\n"
            "6. Conclusion\n"
            "7. References\n\n"
            "The report should answer the research question directly and cite the "
            "retrieved papers wherever claims are made. Use the ACM citation format for consistency, avoiding citing the same paper twice in the same sentence if previously done already. "
        ),
    )

    return [expand_task, search_task, synthesis_task, report_task]
