# Análise financeira com Python para o ClearBank

Se em fevereiro entrou quase o dobro do que em janeiro, como é que fevereiro foi o único mês a fechar no vermelho?

Fui olhar o extrato. Em fevereiro, os créditos somaram R$ 12.800,00. Um único débito, referente à entrada de um veículo, chegou a R$ 12.640,50. A diferença era de R$ 159,50 e ainda faltava descontar o supermercado, a conta de luz e a passagem aérea. Feita a conta, os débitos superaram os créditos em **R$ 2.234,90**.

![Saldo das transações válidas de janeiro a abril de 2026. Fevereiro foi o único mês com saldo negativo.](grafico.png)

Neste desafio da Rocketseat, usei Python para validar um extrato fictício do ClearBank, calcular o saldo de cada mês e identificar as transações que merecem conferência. O extrato reúne quatro clientes. Para saber quanto cada um tinha em conta, eu precisaria separar as movimentações por cliente e conhecer o saldo inicial de cada um.

## O que entrou na conta

Das 29 linhas do [extrato](transacoes.csv), 24 passaram pela validação. Nas outras cinco, encontrei um valor preenchido com letras, um campo de cliente em branco, uma data que não existe, um tipo de operação fora dos previstos e um ID inválido. No período de 5 de janeiro a 30 de abril de 2026, os créditos superaram os débitos em **R$ 11.662,30**.

Uma coisa é descartar uma linha com erro. Outra é sinalizar uma movimentação para conferência. O débito de R$ 12.640,50 em fevereiro e o crédito de R$ 15.250,00 em março entraram nos cálculos e também na lista de alertas. Já o resgate de R$ 10.000,00 ficou de fora da lista, porque a regra do desafio só sinaliza valores acima desse limite.

## Como executar

O projeto usa Python 3.10 ou superior. Para consultar os resultados, basta abrir o [notebook com as células já executadas](desafio-final.ipynb) aqui no GitHub.

### No Google Colab

Baixe o projeto em **Code** e depois em **Download ZIP**. Extraia a pasta e abra `desafio-final.ipynb` no [Google Colab](https://colab.research.google.com/). No painel **Arquivos**, envie `transacoes.csv` e [analise_pandas.py](analise_pandas.py). Em **Ambiente de execução**, selecione **Executar tudo**.

### No Jupyter Notebook

Abra o terminal na pasta que contém os arquivos do projeto e execute os dois comandos abaixo.

```bash
python -m pip install notebook pandas matplotlib
python -m notebook desafio-final.ipynb
```

Com o notebook aberto, execute todas as células em ordem.

## Onde consultar os resultados

O relatório aparece na própria célula de execução e fica salvo em [relatorio.json](relatorio.json). Para cada mês, ele mostra a quantidade de transações, o total de créditos, o total de débitos, o saldo, a média e os valores da maior e da menor movimentação. O arquivo também traz o período analisado, a data de geração, a contagem de linhas válidas e inválidas e os alertas.

A análise principal usa a biblioteca padrão do Python. Repeti a leitura do CSV e o agrupamento mensal com pandas para conferir as contas. Depois de gerar o JSON, você também pode fazer essa comparação no terminal com `python analise_pandas.py`. O Matplotlib salva o gráfico de saldos em [grafico.png](grafico.png).
