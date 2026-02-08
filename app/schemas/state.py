from typing import List, Annotated
import operator
from typing_extensions import TypedDict

from app.schemas.signal import Signal

class AgentState(TypedDict):

    question:str
    signals: Annotated[List[Signal],operator.add]
    final_answer:str

