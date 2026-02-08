from app.llm.model import get_llm

llm = get_llm()


def decision_node(state):

    signals_text = "\n".join(
        f"{s.category.upper()} | score={s.score} | confidence={s.confidence}\n{s.reasoning}"
        for s in state["signals"]
    )

    response = llm.invoke(
        f"""
You are a senior investment advisor.

Below are analyst signals:

{signals_text}

Based on these signals, should the user invest?

Provide a balanced final recommendation.
"""
    )

    return {
        "final_answer": response.content
    }
