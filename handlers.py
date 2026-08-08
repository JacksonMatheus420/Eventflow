from event import Event
from base_handler import BaseHandler
from event_bus import EventBus
from eventos import LOGIN, LOGOUT, FALHA


class LoginHandler(BaseHandler):
    """Executa ações quando ocorre um login."""

    def executar(self, event: Event) -> None:
        print("✔ Login realizado.")


class LogoutHandler(BaseHandler):
    """Executa ações quando ocorre um logout."""

    def executar(self, event: Event) -> None:
        print("✔ Logout realizado.")


class FalhaHandler(BaseHandler):
    """Executa ações quando ocorre uma falha."""

    def executar(self, event: Event) -> None:
        print("⚠ Falha detectada.")


class EmailHandler(BaseHandler):
    """Simula o envio de um e-mail."""

    def executar(self, event: Event) -> None:
        raise Exception("Servidor SMTP indisponível.")


class EstatisticaHandler(BaseHandler):
    """Atualiza as estatísticas do sistema."""

    def executar(self, event: Event) -> None:
        print("✔ Estatísticas atualizadas.")


class InterfaceHandler(BaseHandler):
    """Atualiza a interface da aplicação."""

    def executar(self, event: Event) -> None:
        print("✔ Interface atualizada.")


class AuditorHandler(BaseHandler):
    """Registra informações de auditoria."""

    def executar(self, event: Event) -> None:

        print("\n===== AUDITORIA =====")
        print(f"Evento: {event.nome}")
        print(f"Estado anterior: {event.estado_anterior}")
        print(f"Novo estado: {event.novo_estado}")
        print(f"Horário: {event.horario.strftime('%d/%m/%Y %H:%M:%S')}")
        print("=====================\n")


def registrar_handlers(event_bus: EventBus) -> None:
    """
    Registra todos os handlers do sistema no EventBus.
    """

    # Eventos de Login
    event_bus.registrar(LOGIN, LoginHandler())
    event_bus.registrar(LOGIN, EmailHandler())
    event_bus.registrar(LOGIN, EstatisticaHandler())
    event_bus.registrar(LOGIN, InterfaceHandler())
    event_bus.registrar(LOGIN, AuditorHandler())

    # Evento de Logout
    event_bus.registrar(LOGOUT, LogoutHandler())

    # Evento de Falha
    event_bus.registrar(FALHA, FalhaHandler())