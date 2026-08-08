# EventFlow

Sistema de máquina de estados orientada a eventos desenvolvido em Python.

O projeto foi desenvolvido como estudo prático de Programação Orientada a Objetos (POO), arquitetura orientada a eventos, EventBus, handlers, logging e testes automatizados.

---

## 🎯 Objetivo

O EventFlow simula um sistema que recebe eventos e, de acordo com o estado atual, realiza uma transição para um novo estado.

Exemplo:

```text
DESLOGADO
    │
  LOGIN
    ▼
 LOGADO
    │
  LOGOUT
    ▼
DESLOGADO

                  EVENTO
                     │
                     ▼
           ┌─────────────────┐
           │ Máquina de      │
           │ Estados         │
           └────────┬────────┘
                    │
                    ▼
                  Event
                    │
          ┌─────────┴─────────┐
          │                   │
          ▼                   ▼
       Logger              EventBus
                                │
                 ┌──────────────┼──────────────┐
                 ▼              ▼              ▼
              Handler        Handler        Handler
                 │              │              │
                 ▼              ▼              ▼
               Ação           Ação           Ação

Eventflow/
│
├── tests/
│   ├── test_event_bus.py
│   └── test_maquina.py
│
├── base_handler.py
├── estados.py
├── event.py
├── eventos.py
├── event_bus.py
├── handlers.py
├── historico.json
├── logger.py
├── main.py
├── pytest.ini
└── README.md

📄 Responsabilidade dos arquivos
main.py
É o ponto de entrada da aplicação.
Responsável por:
criar o EventBus;
registrar os handlers;
configurar as transições;
criar a máquina de estados;
enviar os eventos;
exibir o histórico.
maquina.py
Implementa a máquina de estados.
Responsável por:
armazenar o estado atual;
verificar se uma transição é válida;
alterar o estado;
criar objetos Event;
registrar eventos no Logger;
publicar eventos no EventBus.
event.py
Define a estrutura do evento utilizando dataclass.
Um evento contém:
nome;
estado anterior;
novo estado;
horário.
event_bus.py
Implementa o barramento de eventos.
Responsável por:
registrar handlers;
localizar handlers de determinado evento;
publicar eventos;
executar os handlers;
impedir que uma falha em um handler interrompa os demais.
handlers.py
Contém os handlers da aplicação.
Atualmente existem:
LoginHandler
LogoutHandler
FalhaHandler
EmailHandler
EstatisticaHandler
InterfaceHandler
AuditorHandler
Também contém a função:
registrar_handlers(event_bus)
que centraliza o registro dos handlers.
base_handler.py
Define a estrutura base utilizada pelos handlers.
Os handlers herdam dessa classe.
logger.py
Responsável pelo histórico dos eventos.
O histórico é:
armazenado em memória;
salvo no arquivo historico.json;
exibido no terminal.
estados.py
Define os estados utilizados pela máquina.

🔄 Transições
Atualmente a máquina possui as seguintes transições:
DESLOGADO + LOGIN → LOGADO

LOGADO + LOGOUT → DESLOGADO

LOGADO + FALHA → ERRO

ERRO + LOGIN → LOGADO

⚙️ Instalação
1. Clone ou copie o projeto
Entre na pasta do projeto:
cd Eventflow
2. Crie o ambiente virtual
python -m venv .venv
3. Ative o ambiente virtual no Windows
.venv\Scripts\Activate.ps1
4. Instale o pytest
pip install pytest


▶️ Executando o projeto
Com o ambiente virtual ativado:
python main.py
O sistema processará os seguintes eventos:
LOGIN
LOGOUT
LOGIN
FALHA

🧪 Executando os testes
Para executar os testes automatizados:
python -m pytest
Resultado esperado:
5 passed
Os testes verificam principalmente:
funcionamento da máquina de estados;
transições;
publicação de eventos;
execução dos handlers;
funcionamento do EventBus;
comportamento quando um handler apresenta erro.

🛡️ Tratamento de erros
Um dos comportamentos importantes do EventFlow é o isolamento dos erros dos handlers.
O EmailHandler, por exemplo, atualmente simula uma falha:
raise Exception("Servidor SMTP indisponível.")
O EventBus captura essa exceção.
O fluxo é:
EmailHandler
     │
     ▼
   ERRO
     │
     ▼
EventBus captura
     │
     ▼
Outros handlers continuam

📝 Exemplo de saída
Ao executar:
python main.py
o sistema apresenta informações semelhantes a:
✔ Login realizado.
Erro ao executar EmailHandler: Servidor SMTP indisponível.
✔ Estatísticas atualizadas.
✔ Interface atualizada.

===== AUDITORIA =====
Evento: LOGIN
Estado anterior: DESLOGADO
Novo estado: LOGADO
=====================

✔ Logout realizado.

✔ Login realizado.
Erro ao executar EmailHandler: Servidor SMTP indisponível.
✔ Estatísticas atualizadas.
✔ Interface atualizada.

===== AUDITORIA =====
Evento: LOGIN
Estado anterior: DESLOGADO
Novo estado: LOGADO
=====================

⚠ Falha detectada.

14:58:05 | DESLOGADO --LOGIN--> LOGADO
14:58:05 | LOGADO --LOGOUT--> DESLOGADO
14:58:05 | DESLOGADO --LOGIN--> LOGADO
14:58:05 | LOGADO --FALHA--> ERRO

🧠 Conceitos estudados
O EventFlow v1 foi utilizado para estudar e praticar:
Máquina de Estados
Estrutura que possui estados e regras de transição entre eles.
Arquitetura orientada a eventos
O sistema reage à ocorrência de eventos.
EventBus
Responsável por distribuir os eventos para os handlers registrados.
Handler
Componente responsável por executar uma ação quando determinado evento acontece.
Herança
Os handlers utilizam uma classe base:
BaseHandler
    │
    ├── LoginHandler
    ├── LogoutHandler
    ├── EmailHandler
    ├── FalhaHandler
    └── ...
Polimorfismo
O EventBus consegue executar diferentes handlers através da mesma interface:
handler.executar(evento)
Separação de responsabilidades
Cada componente possui uma responsabilidade específica.
Testes automatizados
O comportamento do sistema é validado utilizando pytest.
🧪 Testes implementados
O projeto possui testes para:
publicação de eventos;
execução de handlers;
transições da máquina de estados;
mudança de estados;
comportamento do EventBus quando um handler apresenta erro.
Atualmente:
5 testes passando
🚧 Limitações da versão 1
O EventFlow v1 é um projeto educacional.
Algumas funcionalidades ainda não foram implementadas:
persistência em banco de dados;
API HTTP;
autenticação;
processamento assíncrono;
filas de mensagens;
configuração externa;
sistema avançado de observabilidade;
interface gráfica;
execução distribuída.

🚀 Possíveis evoluções
Para versões futuras, algumas possibilidades são:
organização do projeto em pacotes;
configuração externa;
persistência em banco de dados;
API utilizando FastAPI;
processamento assíncrono;
filas de eventos;
melhorias no sistema de logging;
novos testes automatizados;
integração com serviços externos.

📚 Objetivo educacional
O EventFlow foi desenvolvido como um projeto prático para transformar conceitos teóricos de Python e Engenharia de Software em uma aplicação funcional.
Durante o desenvolvimento foram praticados conceitos como:
Python
   │
   ├── POO
   ├── Herança
   ├── Polimorfismo
   ├── Dataclasses
   ├── Exceções
   ├── Módulos
   └── Type Hints
        │
        ▼
Arquitetura
   │
   ├── Máquina de Estados
   ├── EventBus
   ├── Handlers
   └── Separação de responsabilidades
        │
        ▼
Qualidade
   │
   ├── Testes automatizados
   └── Tratamento de erros

   
📌 Versão
EventFlow v1.0.0
Primeira versão funcional do projeto.
👨‍💻 Autor
Projeto desenvolvido como estudo prático de Python, Programação Orientada a Objetos, arquitetura orientada a eventos e testes automatizados.