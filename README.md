# TechFlow Core

Sistema CLI em Python para cadastro, consulta, atualização e exclusão de demandas de serviço, desenvolvido na Unidade Curricular de **Desenvolvimento de Sistemas I**.

---

## Objetivo

Organizar solicitações de clientes em memória, garantindo integridade dos dados por meio de validações de entrada e oferecendo consultas externas de endereço (ViaCEP) e cotação de moedas (AwesomeAPI).

---

## Estrutura do Projeto

- `main.py` — Ponto de entrada do sistema e inicialização do menu principal.
- `gerenciador_demandas.py` — Lógica de CRUD em memória (`cadastrar`, `listar`, `buscar`, `atualizar`, `excluir`) e menu interativo.
- `utils.py` — Funções utilitárias de validação e formatação (`validar_texto`, `validar_prioridade`, `formatar_cep`, entre outras).
- `integracoes_api.py` — Consumo de APIs externas (ViaCEP e AwesomeAPI) usando `urllib.request` e `json`.
- `pratica_clean_code.py` — Refatoração aplicando boas práticas e PEP 8.
- `teste_ambiente.py` — Verificação inicial do ambiente Python.
- `REQUISITOS.md` — Especificação dos Requisitos Funcionais (RF) e Não Funcionais (RNF).
- `TESTES.md` — Plano de testes funcionais executados no terminal (Versão Beta).
- `KANBAN.md` — Organização das tarefas por etapas.
- `ATA_REPRIORIZACAO.md` — Registro de alinhamento de escopo e prioridades.
- `RELATORIO_TECNICO.md` — Parecer técnico sobre a arquitetura CLI escolhida.

---

## Como Executar

1. Certifique-se de ter o **Python 3** instalado.
2. Abra o terminal dentro da pasta do projeto (`techflow_core`).
3. Execute o sistema com:

```bash
python main.py
