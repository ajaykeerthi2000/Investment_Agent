from app.schemas.signal import Signal
from app.llm.model import get_llm


llm = get_llm()

structured_llm = llm.with_structured_output(Signal)

def positive_node(state):
    prompt = f"""Evaluate the growth potential of the company mentioned below.
Question: 
{state['question']}
Return a score from 0-10 where 10 is extremely strong growth.
"""
    response = structured_llm.invoke(prompt)
    return {'signals': [response]}