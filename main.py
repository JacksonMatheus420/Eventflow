from maquina import MaquinaDeEstados
from estados import DESLOGADO, LOGADO, ERRO
from eventos import LOGIN, LOGOUT, FALHA
from event_bus import EventBus
from handlers import registrar_handlers


transicoes = {
    (DESLOGADO, LOGIN): LOGADO,
    (LOGADO, LOGOUT): DESLOGADO,
    (LOGADO, FALHA): ERRO,
    (ERRO, LOGIN): LOGADO,
}

def main():
    """Inicializa e executa o EventFlow."""

    event_bus = EventBus()

    registrar_handlers(event_bus)


    maquina = MaquinaDeEstados(
        DESLOGADO,
        transicoes,
        event_bus
    )


    maquina.processar_evento(LOGIN)
    maquina.processar_evento(LOGOUT)
    maquina.processar_evento(LOGIN)
    maquina.processar_evento(FALHA)

    maquina.logger.mostrar_historico()

if __name__ == "__main__":
    main()  