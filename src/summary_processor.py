
import os

from dotenv import load_dotenv
from google import genai


load_dotenv()


def summarize_paper(pages):

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("GEMINI_API_KEY not found in .env file.")

    if not pages:
        return "No paper content available."

    client = genai.Client(api_key=api_key)

    # Combine extracted pages
    paper_text = ""

    for page in pages:
        paper_text += f"""
[Page {page['page']}]
{page['text']}
"""

    prompt = f"""
You are ResearchMate, an AI scientific research assistant.

Analyze the following scientific paper and generate a structured
summary in clear academic English.

Use ONLY the information provided in the paper.
Do not invent information.

Organize the summary using these sections:

1. Research Problem:
   What problem does the paper address?

2. Objectives:
   What are the main objectives of the research?

3. Methodology:
   What methods, techniques, models or experiments are used?

4. Main Contributions:
   What are the main contributions of this paper?

5. Results and Conclusions:
   What are the main findings and conclusions?

6. Limitations:
   What limitations are explicitly mentioned in the paper?
   If none are mentioned, say so.

Include page references such as [Page 2] when possible.
If information is missing, clearly indicate that.

SCIENTIFIC PAPER:

{paper_text}
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text



def compare_papers(selected_papers):
    """
    Compare multiple scientific papers using Gemini.
    """

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("GEMINI_API_KEY not found in .env file.")

    if len(selected_papers) < 2:
        return "Please select at least two papers to compare."

    client = genai.Client(api_key=api_key)

    papers_context = ""

    for index, paper in enumerate(selected_papers, start=1):

        paper_text = ""

        for page in paper["pages"]:
            paper_text += (
                f"\n[Page {page['page']}]\n"
                f"{page['text']}\n"
            )

        # Limit context size for each paper
        paper_text = paper_text[:18000]

        papers_context += f"""
========================================
PAPER {index}: {paper['name']}
========================================
{paper_text}

"""

    prompt = f"""
You are ResearchMate, an AI scientific research assistant.

Your task is to compare the following scientific papers.

Use ONLY the information provided in the papers.
Do not invent facts or assume missing information.

Compare the papers using these sections:

1. Research Problem
   - What problem does each paper address?

2. Objectives
   - What are the main objectives of each paper?

3. Methodology
   - What methods or approaches are used?
   - Identify similarities and differences.

4. Main Contributions
   - What does each paper contribute?

5. Results and Conclusions
   - Compare the main findings and conclusions.

6. Limitations
   - Identify limitations explicitly mentioned in the papers.
   - If limitations are not mentioned, say so.

7. Similarities and Differences
   - Highlight the most important similarities and differences.

8. Overall Comparative Analysis
   - Explain how the papers complement or differ from each other.

IMPORTANT:
- Organize the comparison clearly.
- Use the paper titles when discussing each paper.
- Include page references such as [Paper 1, Page 2].
- Do not confuse information from different papers.
- If information is missing, clearly indicate that.
- Do not declare one paper better without evidence.

SCIENTIFIC PAPERS:
{papers_context}

Write the comparison in clear academic English.
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text


def generate_synthesis(selected_papers):
    """
    Generate a scientific literature synthesis
    from multiple selected papers using Gemini.
    """

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("GEMINI_API_KEY not found in .env file.")

    if len(selected_papers) < 2:
        return "Please select at least two papers for synthesis."

    client = genai.Client(api_key=api_key)

    papers_context = ""

    for index, paper in enumerate(selected_papers, start=1):

        paper_text = ""

        for page in paper["pages"]:
            paper_text += (
                f"\n[Page {page['page']}]\n"
                f"{page['text']}\n"
            )

        # Limit context size for each paper
        paper_text = paper_text[:18000]

        papers_context += f"""
========================================
PAPER {index}: {paper['name']}
========================================
{paper_text}
"""

    prompt = f"""
You are ResearchMate, an AI scientific research assistant.

Your task is to generate a comprehensive scientific
literature synthesis based on the provided papers.

Use ONLY the information contained in these papers.
Do not invent facts, results, references, or conclusions.

Organize the synthesis using the following sections:

1. Introduction and Research Context
   - Introduce the general research topic.
   - Explain its scientific importance based on the papers.

2. Research Problems and Objectives
   - Identify the main problems addressed.
   - Summarize the objectives of the different papers.

3. Methodological Approaches
   - Describe the methods, techniques, models, or experiments.
   - Explain how the approaches relate to each other.

4. Main Findings and Contributions
   - Present the important findings of each paper.
   - Highlight their scientific contributions.

5. Similarities and Differences
   - Identify common themes and contrasting perspectives.

6. Research Gaps and Limitations
   - Discuss explicitly mentioned limitations.
   - Identify unanswered questions supported by the papers.
   - Do not invent limitations.

7. Overall Scientific Synthesis
   - Connect the findings across the papers.
   - Explain how the papers complement each other.

8. Conclusion and Future Perspectives
   - Summarize the main insights.
   - Mention future directions only when supported by the papers.

9. References
   - List the provided paper titles.
   - Include relevant page references.

IMPORTANT RULES:
- Write in clear academic English.
- Use descriptive headings and structured paragraphs.
- Clearly distinguish the information from each paper.
- Include citations using this format:
  [Paper Name, Page X]
- Support important claims with page references.
- If information is missing, clearly indicate that.
- Do not claim that all papers agree if they do not.
- Do not introduce external information.

SCIENTIFIC PAPERS:
{papers_context}

Generate the complete literature synthesis.
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text
