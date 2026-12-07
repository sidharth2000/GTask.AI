from typing import TypedDict,Literal,Any

from gtaskbot.schemas.enum import AgentName



class Message(TypedDict):
    # Identity
    role: Literal["user","assisstant","tool"]
    agent: AgentName
    # message
    content: str
    # tool request
    tool_name: str
    tool_call_id : str
    tool_args: dict[str,Any]
    # tool result
    tool_result: Any
    
class ExecutionStep(TypedDict):
    agent: AgentName
    depends_on: list[AgentName]
    status: Literal[
        "pending",
        "running",
        "completed",
        "failed",
    ]
    
class ExecutionPlan(TypedDict):
    steps: list[ExecutionStep]

class GTaskBotState(TypedDict):
    # current message
    current_message: str
    # conversation history - including individual agent,tool outputs
    conversation_history:list[Message]
    # execution plan
    execution_plan: ExecutionPlan
    