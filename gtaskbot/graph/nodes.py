from gtaskbot.graph.state import GTaskBotState


# Constructs / Updates  execution plan for every incoming message 
def intent_coordinator_agent(state:GTaskBotState):
    pass 
# Agent solely responsible for read activity of google tasks
def task_discovery_agent(state:GTaskBotState):
    pass
# Agent solely responsible for create, update and completion activities of google tasks
def task_management_agent(state:GTaskBotState):
    pass 
# Agent solely responsible for deletion and recovery of tasks with HITL
def task_recovery_agent(state:GTaskBotState):
    pass 
# Agent responsible for replying or rerouting again
def response_coordinator_agent(state:GTaskBotState):
    pass 