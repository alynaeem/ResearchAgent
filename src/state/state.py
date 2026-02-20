import operator
from typing import TypedDict
from typing_extensions import Annotated
from langchain_core.messages import AnyMessage

class AgentState(TypedDict):

    messages : Annotated[list[AnyMessage], operator.add]


