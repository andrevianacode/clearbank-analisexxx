# Análise financeira com Python para o ClearBank

Neste [notebook](desafio-final.ipynb), mostro como transformar um extrato bancário em um relatório mensal usando Python. A partir de um arquivo CSV, explico como conferir os lançamentos, calcular quanto entrou e saiu a cada mês e identificar as movimentações que merecem uma segunda olhada.

Para este desafio da Rocketseat, usei dados fictícios de quatro clientes do ClearBank. Um dos resultados me chamou a atenção.

## Por que fevereiro fechou no vermelho?

Em janeiro entraram R$ 6.650,40. Em fevereiro, R$ 12.800,00. Se entrou quase o dobro, como é que fevereiro foi o único mês em que saiu mais dinheiro do que entrou?

A resposta aparece no extrato. Um dos clientes deu R$ 12.640,50 de entrada na compra de um veículo. A diferença entre o total de créditos e esse único débito era de R$ 159,50. E ainda faltava descontar o supermercado, a conta de luz e a passagem aérea. Feita a conta, os débitos superaram os créditos em **R$ 2.234,90**.

![Saldo das transações válidas de janeiro a abril de 2026. Fevereiro foi o único mês com saldo negativo.](grafico.png)

Esse resultado diz respeito ao conjunto das movimentações. Para saber se algum dos quatro clientes ficou com a conta no vermelho, seria preciso separar os lançamentos por cliente e conhecer o saldo inicial de cada um.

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
