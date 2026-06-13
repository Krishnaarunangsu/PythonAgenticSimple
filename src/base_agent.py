
from abc import ABC, abstractmethod
from outage_state import OutageState


#===========================================
# BASE AGENT
#===========================================
class Agent(ABC):
    @abstractmethod
    def execute(self, state):
        pass