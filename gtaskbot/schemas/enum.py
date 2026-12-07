from enum import Enum

class AgentName(str,Enum):
    TASK_DISCOVERY = "task_discovery"
    TASK_MANAGEMENT = "task_management"
    TASK_RECOVERY = "task_recovery"