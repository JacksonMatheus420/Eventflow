from event_bus import EventBus
from event import Event


class FakeHandler:

    def __init__(self):
        self.executado = False

    def executar(self, event):
        self.executado = True


class HandlerComErro:

    def executar(self, event):
        raise Exception("Erro proposital")


def test_event_bus_publica_evento():

    bus = EventBus()

    handler = FakeHandler()

    bus.registrar("LOGIN", handler)

    evento = Event(
        nome="LOGIN",
        estado_anterior="DESLOGADO",
        novo_estado="LOGADO"
    )

    bus.publicar(evento)

    assert handler.executado is True


def test_event_bus_continua_apos_erro():

    bus = EventBus()

    handler_com_erro = HandlerComErro()
    handler_normal = FakeHandler()

    bus.registrar("LOGIN", handler_com_erro)
    bus.registrar("LOGIN", handler_normal)

    evento = Event(
        nome="LOGIN",
        estado_anterior="DESLOGADO",
        novo_estado="LOGADO"
    )

    bus.publicar(evento)

    assert handler_normal.executado is True