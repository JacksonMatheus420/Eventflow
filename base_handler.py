from abc import ABC, abstractmethod

from event import Event

class BaseHandler(ABC):

    @abstractmethod

    def executar(self, event: Event) -> None:
        pass