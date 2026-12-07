from enum import Enum

class AgentName(str,Enum):
    INTENT_COORDINATOR_AGENT = "intent_coordinator_agent"
    TASK_DISCOVERY_AGENT = "task_discovery_agent"
    TASK_MANAGEMENT_AGENT = "task_management_agent"
    TASK_RECOVERY_AGENT = "task_recovery_agent"
    RESPONSE_COORDINATOR_AGENT = "response_coordinator_agent"
    
class MessageRole(str, Enum):
    USER = "user"
    BOT = "bot"
    
class TraceStatus(str, Enum):
    RUNNING = "running"
    COMPLETED = "completed"
    INTERRUPTED = "interrupted"
    
class SpanStatus(str, Enum):
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    INTERRUPTED = "interrupted"
    