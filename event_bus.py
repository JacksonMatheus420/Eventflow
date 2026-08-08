from event import Event

class EventBus:

    """
Implementa um barramento de eventos (Event Bus).

Permite registrar handlers para eventos específicos
e publica os eventos para todos os handlers registrados.
"""

    def __init__(self):

        self.handlers = {}

    def registrar(
            self,
            evento: str,
            handler
) -> None:
        """Registra um handler para um evento."""

        if evento not in self.handlers:

            self.handlers[evento] = []

        self.handlers[evento].append(handler)  

    def publicar(self, evento: Event) -> None:
        """Publica um evento para todos os handlers registrados."""

        handlers = self.handlers.get(evento.nome, [])

        for handler in handlers:

            try:
                handler.executar(evento)

            except Exception as erro:

                print(
                    f"Erro ao executar "
                    f"{handler.__class__.__name__}: {erro}"
                )

    