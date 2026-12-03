# ETAPA 02 – ENGENHARIA DE REQUISITOS
**Projeto:** TechFlow Core  
**Unidade Curricular:** Desenvolvimento de Sistemas I – Python CLI

## 1. Objetivo do Sistema

O TechFlow Core tem como objetivo cadastrar solicitações de clientes e controlar os serviços, permitindo organizar e acompanhar as demandas de maneira simples e eficiente.

## 2. Requisitos Funcionais (RF)

Os requisitos funcionais descrevem as funções que o sistema deverá executar.

**RF01 – Cadastrar demandas:** O sistema deverá permitir cadastrar solicitações informando nome do cliente, telefone, título e descrição do serviço.

**RF02 – Listar demandas:** O sistema deverá apresentar as solicitações cadastradas, separadas pelos status: aguardando atendimento, em atendimento e finalizada.

**RF03 – Buscar demandas:** O sistema deverá permitir localizar uma solicitação pelo nome do cliente ou pelo título do serviço.

**RF04 – Atualizar status:** O sistema deverá permitir atualizar o status de uma solicitação para aguardando atendimento, em atendimento ou finalizada.

**RF05 – Excluir demandas:** O sistema deverá permitir localizar uma solicitação pelo nome do cliente e solicitar confirmação antes de excluí-la.

**RF06 – Consultar CEP:** O sistema deverá permitir consultar informações de endereço por meio de um CEP, apresentando rua, bairro, cidade, estado e CEP.

**RF07 – Consultar cotação:** O sistema deverá permitir consultar as cotações do dólar, euro e libra em relação ao real.

## 3. Requisitos Não Funcionais (RNF)

Os requisitos não funcionais descrevem os padrões de qualidade e funcionamento do sistema.

### 3.1 Segurança

**RNF01:** O sistema deverá verificar se os dados digitados estão corretos antes de aceitá-los.

**RNF02:** O sistema deverá proteger os dados cadastrados e solicitar confirmação antes de alterações importantes.

### 3.2 Integridade

**RNF03:** O sistema deverá impedir que duas solicitações tenham o mesmo número de identificação.

**RNF04:** O sistema deverá impedir o cadastro quando faltar alguma informação obrigatória, como nome do cliente ou título do serviço.

### 3.3 Usabilidade

**RNF05:** O sistema deverá possuir um menu simples e apresentar mensagens de orientação para ajudar o usuário durante a utilização.

### 3.4 Desempenho

**RNF06:** O sistema deverá responder rapidamente aos comandos e realizar consultas sem demora excessiva.

## 4. Considerações Finais

Os requisitos definidos neste documento estabelecem as funcionalidades e os padrões de qualidade esperados para o TechFlow Core.

Este documento servirá como referência para as próximas etapas de desenvolvimento, orientando a construção e os testes do sistema.

**Documento referente à Etapa 02 – Engenharia de Requisitos.**