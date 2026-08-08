from logger import Logger
from event import Event


class MaquinaDeEstados:


    """
    Implementa uma máquina de estados orientada a eventos.

    Recebe eventos, valida transições e publica o resultado
    para os handlers registrados.
    """

    def __init__(self, estado_inicial: str, transicoes: dict, event_bus) -> None:
        self.estado = estado_inicial
        self.transicoes = transicoes
        self.logger = Logger()
        self.event_bus = event_bus


    def obter_estado(self) -> str:
        return self.estado  


    def processar_evento(self, evento: str) -> bool :

        """ Processa um evento.
            Caso exista uma transição válida,
            altera o estado da máqiuina,
            registra no EventBus.

            Retorna True quando a transição acontece.
            Caso contrário retorna False.
        """
        
        chave = (self.estado, evento)

        novo_estado = self.transicoes.get(chave)

        if novo_estado is None:
            return False

        estado_anterior = self.estado
        self.estado = novo_estado

        evento_obj = Event(
            nome=evento,
            estado_anterior=estado_anterior,
            novo_estado=novo_estado
        )

        self.logger.registrar(evento_obj)

        self.event_bus.publicar(evento_obj)

        return True

            
        