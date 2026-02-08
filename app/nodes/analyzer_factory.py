from app.schemas.signal import Signal
from app.llm.model import get_llm

llm = get_llm()
structured_llm = llm.with_structured_output(Signal)


def create_analyzer_node(category: str, instruction: str):
    """
    Factory that generates analyzer nodes dynamically.
    """

    def node(state):
        response = structured_llm.invoke(
            f"""
You are an investment analyst.

CATEGORY: {category}

TASK:
{instruction}

Company Question:
{state['question']}

Return a structured signal with:
- category
- score (0-10)
- confidence (0-1)
- reasoning
"""
        )

        return {
            "signals": [response]
        }

    return node
