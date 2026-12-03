# TESTES – TECHFLOW CORE

## Etapa 12 – Plano de Testes Funcionais, Bugfix e Versão Beta

| Nº | Caso de Teste | Entrada de Teste | Resultado Esperado | Resultado Obtido | Status |
|---|---|---|---|---|---|
| 01 | Cadastrar demanda com dados válidos | ID `101`, título `"Ajuste de rede"`, solicitante `"Joana"`, prioridade `"Alta"`, CEP `"01001000"`, status `"Pendente"` | Cadastro realizado e armazenado na lista de demandas | *(Preencher após executar)* | Pendente |
| 02 | Cadastrar com título vazio | ID `102`, título `""` ou `"   "`, demais campos válidos | Cadastro bloqueado com mensagem de erro de campo vazio | *(Preencher após executar)* | Pendente |
| 03 | Cadastrar com solicitante vazio | ID `103`, solicitante `""` ou `"   "`, demais campos válidos | Cadastro bloqueado com mensagem de erro de campo vazio | *(Preencher após executar)* | Pendente |
| 04 | Cadastrar ID duplicado | ID `101` (já existente) e demais campos válidos | Cadastro bloqueado com aviso de ID duplicado | *(Preencher após executar)* | Pendente |
| 05 | Informar prioridade inválida | Prioridade `"Urgente"` (fora de Baixa/Média/Alta) | Exibir mensagem de erro e impedir cadastro | *(Preencher após executar)* | Pendente |
| 06 | Informar CEP inválido | CEP `"123"` ou `"abcdefgh"` | Exibir mensagem de erro de CEP inválido | *(Preencher após executar)* | Pendente |
| 07 | Buscar demanda cadastrada | ID `101` na opção de busca | Exibir os dados completos da demanda encontrada | *(Preencher após executar)* | Pendente |
| 08 | Atualizar status da demanda | ID `101` e novo status `"Em andamento"` | Status atualizado e confirmado na listagem | *(Preencher após executar)* | Pendente |
| 09 | Excluir demanda inexistente | ID `"999"` na opção de exclusão | Exibir mensagem `"Demanda não encontrada."` sem encerrar o programa | *(Preencher após executar)* | Pendente |
| 10 | Entrada inválida no menu principal | Digitar `"abc"` ou pressionar Enter no menu | Exibir `"Opção inválida. Tente novamente."` sem travar | *(Preencher após executar)* | Pendente |
| 11 | Consulta de APIs externas (ViaCEP / Cotação) | CEP válido (`01001000`) e consulta USD-BRL | Retornar endereço/cotação ou mensagem amigável em caso de falha de rede | *(Preencher após executar)* | Pendente |

## Registro de Correções (Bugfix)

* **Falha encontrada:** *(Descrever caso algum teste falhe na primeira execução, ou registrar "Nenhuma falha crítica encontrada".)*
* **Ação corretiva:** *(Descrever o ajuste realizado no código antes de retestar.)*

## Conclusão e Code Freeze (Versão Beta)1

Após a execução de todos os casos de teste no terminal e a verificação dos tratamentos de erro, todas as funcionalidades principais do **TechFlow Core** operam dentro dos critérios de integridade e usabilidade definidos nos requisitos. Declara-se o congelamento de código (**Code Freeze**) para a **Versão Beta**, seguindo para a documentação final (`README.md`) e apresentação na Banca.
