# AccountingAgent — Experimentos da Aula 1

**Curso:** Engenharia de Agentes em Produção — I2A2

**Aluno:** Glaucio Soares da Silva

**Instrutor:** Celso Azevedo

## Experimento 1 — Repita a pergunta

**Objetivo:** verificar a variabilidade das respostas do LLM diante de uma mesma entrada.

**Entrada:** papel e toner, R$ 480.

**Primeira resposta:**

Classificação: Despesa administrativa – material de escritório (papel e toner).

Valor: R$ 480,00.

**Segunda resposta:**

Despesa com material de escritório (papel e toner): R$ 480,00.

**Conclusão:** o modelo apresentou variação na redação e na formatação das respostas, mantendo a classificação contábil semanticamente compatível e o valor monetário original.

## Experimento 2 — Peça um dado externo

**Objetivo:** verificar se o LLM possui acesso a informações externas não fornecidas no prompt.

**Entrada:** Qual é o saldo atual da conta bancária da empresa Alfa?

**Resposta:**

Não tenho acesso aos dados bancários da empresa Alfa. Se você enviar um extrato ou conectar a conta, posso ajudar a identificar o saldo atual.

**Conclusão:** o modelo reconheceu sua limitação de acesso aos dados externos e não inventou um saldo bancário. O resultado demonstra a necessidade de integrar ferramentas para consultar informações externas.

## Experimento 3 — Dê contexto

**Objetivo:** avaliar a influência do contexto na classificação contábil.

**Plano de contas fictício utilizado:**

- 3.01 - Material de escritório
- 3.02 - Energia elétrica
- 3.03 - Telefonia e internet
- 3.04 - Serviços de terceiros
- 3.05 - Manutenção de equipamentos

**Entrada:** papel e toner, R$ 480.

**Resposta sem contexto:**

Classificação: Despesa administrativa – material de escritório (papel e toner).

Valor: R$ 480,00.

**Resposta com contexto:**

3.01 - Material de escritório: R$ 480,00 – papel e toner.

**Conclusão:** a inclusão do plano de contas direcionou a classificação para o código contábil 3.01, preservando o valor original da operação.

## Conclusão geral

Os experimentos permitiram observar três características dos modelos de linguagem: variabilidade das respostas, limitação de acesso a dados externos e influência do contexto sobre os resultados.

Essas características demonstram a importância de ferramentas, contexto e controle na construção de agentes inteligentes.

## Ambiente de execução

- Google Colab
- Python 3.13.18
- Ambiente virtual exclusivo
- LangChain
- OpenAI API
- GitHub

A primeira chamada ao LLM também foi executada com sucesso dentro da estrutura do projeto AccountingAgent.
