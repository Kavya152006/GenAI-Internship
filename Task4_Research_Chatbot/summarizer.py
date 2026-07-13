from llm.generate_answer import generate_answer

def summarize_paper(title, abstract):

    prompt = f"""
Research Paper Title:
{title}

Research Paper Abstract:
{abstract}

Give a concise summary in simple language.

Include:
1. Main idea
2. Key contribution
3. Applications
"""

    return generate_answer(prompt, abstract)