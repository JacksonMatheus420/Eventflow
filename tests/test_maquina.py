from maquina import MaquinaDeEstados
from event_bus import EventBus

from estados import DESLOGADO, LOGADO
from eventos import LOGIN, LOGOUT, FALHA



def test_login_muda_estado():

    transicoes = {
        (DESLOGADO, LOGIN): LOGADO,
        (LOGADO, LOGOUT): DESLOGADO
    }

    event_bus = EventBus()

    maquina = MaquinaDeEstados(
        DESLOGADO,
        transicoes,
        event_bus
    )

    maquina.processar_evento(LOGIN)

    assert maquina.estado == LOGADO

def test_logout_muda_estado():

    transicoes = {
        (DESLOGADO, LOGIN): LOGADO,
        (LOGADO, LOGOUT): DESLOGADO,
    }

    event_bus = EventBus()

    maquina = MaquinaDeEstados(
        DESLOGADO,
        transicoes,
        event_bus
    )

    maquina.processar_evento(LOGIN)
    maquina.processar_evento(LOGOUT)

    assert maquina.estado == DESLOGADO

def test_evento_invalido_nao_muda_estado():

    transicoes = {
        (DESLOGADO, LOGIN): LOGADO,
        (LOGADO, LOGOUT): DESLOGADO
    }

    event_bus = EventBus()

    maquina = MaquinaDeEstados(
        DESLOGADO,
        transicoes,
        event_bus
    )

    resultado = maquina.processar_evento(FALHA)

    assert resultado is False

    assert maquina.estado == DESLOGADO