from datetime import datetime
import json


class Logger:
    """
    Responsável por registrar os eventos processados.

    Mantém um histórico em memória
    e também salva os registros em um arquivo JSON.
    """

    def __init__(self):
        self.historico = []

    def registrar(self, event) -> None:
        """
        Registra  um evento no historico 
        e atualiza o arquivo JSON.
        """

        self.historico.append(str(event))

        self.salvar_json()
    


    def salvar_json(self):
        """Salva o histórico em um arquivo JSON."""


        dados = []

        for evento in self.historico:

            dados.append(evento)

        with open(
            "historico.json",
            "w",
            encoding="utf-8"
        ) as arquivo:

            json.dump(
                self.historico,
                arquivo,
                indent=4,
                ensure_ascii=False
            )   

    
    def mostrar_historico(self):
        """Exibe todos os eventos registrados."""

        for registro in self.historico:
            print(registro)    