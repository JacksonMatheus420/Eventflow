from dataclasses import dataclass, field
from datetime import datetime

@dataclass
class Event:
    """
    Representa um evento ocorrido na máquina de estados.

    Armazena o nome do evento, o estado anterior,
    o novo estado e o horário em que ocorreu.
    """

    nome : str

    estado_anterior: str

    novo_estado: str

    horario: datetime = field(
        default_factory=datetime.now
    )

    def __str__(self) -> str:
        """Retorna uma representação legível do evento."""

        return (
            f"{self.horario.strftime('%H:%M:%S')} | "
            f"{self.estado_anterior}"
            f" --{self.nome}--> "
            f"{self.novo_estado}"
        )