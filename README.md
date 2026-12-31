# ClearBank · Análise financeira com Python

[Notebook executado](desafio-final.ipynb) · [CSV de exemplo](transacoes.csv) · [Relatório JSON](relatorio.json)

Projeto do desafio prático da Rocketseat. O notebook valida transações bancárias, calcula sete indicadores por mês e identifica movimentações acima de R$ 10.000,00 para revisão. Todos os dados são fictícios.

## Resultados do exemplo

Entre 5 de janeiro e 30 de abril de 2026, **24 das 29 transações** passaram pela validação. Os créditos superaram os débitos em **R$ 11.662,30** no período. Fevereiro foi o único mês com saldo negativo.

![Saldo mensal de janeiro a abril de 2026. Fevereiro fechou com déficit de R$ 2.234,90 e março registrou o maior saldo positivo, R$ 6.386,50.](grafico.png)

| Mês | Transações | Créditos | Débitos | Saldo |
| --- | ---: | ---: | ---: | ---: |
| Janeiro | 6 | R$ 6.650,40 | R$ 2.636,65 | R$ 4.013,75 |
| Fevereiro | 6 | R$ 12.800,00 | R$ 15.034,90 | −R$ 2.234,90 |
| Março | 6 | R$ 15.750,00 | R$ 9.363,50 | R$ 6.386,50 |
| Abril | 6 | R$ 6.600,00 | R$ 3.103,05 | R$ 3.496,95 |
| **Total** | **24** | **R$ 41.800,40** | **R$ 30.138,10** | **R$ 11.662,30** |

Os dois alertas correspondem ao débito de R$ 12.640,50 (ID 11) e ao crédito de R$ 15.250,00 (ID 16). O crédito de R$ 10.000,00 (ID 8) ficou exatamente no limite. A transação de R$ 11.000,00 com ID `X26` foi descartada na validação. As outras quatro rejeições foram causadas por valor não numérico, cliente ausente, data inexistente e tipo inválido.

## Como executar

### Google Colab

1. Extraia o ZIP. Abra o [Google Colab](https://colab.research.google.com/) e carregue `desafio-final.ipynb`.
2. No painel **Arquivos**, envie `transacoes.csv` e `analise_pandas.py` para a pasta de execução.
3. Use **Ambiente de execução → Executar tudo**. O relatório aparece na seção 8. Baixe o JSON e o gráfico pelo painel **Arquivos** se quiser guardar uma nova execução.

### Jupyter local

Use Python 3.10 ou superior. Na pasta do projeto, execute os comandos abaixo.

```bash
python -m pip install notebook pandas matplotlib
python -m notebook desafio-final.ipynb
```

Selecione **Executar todas as células**. A solução principal usa a biblioteca padrão do Python. As seções opcionais usam pandas e Matplotlib.

## Arquivos e saídas

| Arquivo | Finalidade |
| --- | --- |
| [desafio-final.ipynb](desafio-final.ipynb) | Código por etapas, testes e saídas salvas |
| [transacoes.csv](transacoes.csv) | Entrada de exemplo em UTF-8, com vírgula como separador e ponto decimal |
| [relatorio.json](relatorio.json) | Data de geração, contagem de linhas aceitas e rejeitadas, resumo mensal, alertas e período |
| [analise_pandas.py](analise_pandas.py) | Validação independente, agrupamento com `groupby` e comparação com a solução nativa |
| [grafico.png](grafico.png) | Gráfico de barras do saldo de cada mês |

Para repetir a comparação fora do notebook, execute `python analise_pandas.py` na mesma pasta. O script confere os totais, as métricas por mês e os alertas com o JSON já gerado. Se mudar o arquivo de entrada, execute o notebook novamente antes de comparar.

## Regras da análise

- Mantenha o cabeçalho `id,data,cliente_id,tipo,valor,descricao,categoria`. O leitor aceita descrições entre aspas com vírgulas.
- O ID deve conter apenas dígitos. Só a primeira ocorrência válida de cada ID entra na análise. O cliente é obrigatório, a data deve existir no formato `AAAA-MM-DD` e o tipo deve ser `credito` ou `debito`.
- Os valores devem ser positivos e representáveis em centavos. Os cálculos usam centavos inteiros. A média considera o valor de todas as movimentações, independentemente do tipo, e arredonda meio centavo para cima.
- O resumo mensal inclui quantidade, total de créditos, total de débitos, saldo, média, maior valor e menor valor. O saldo mede a variação líquida das transações registradas.
- A regra de alerta é estrita. Cada movimentação válida acima de `LIMITE_SUSPEITO` permanece nos cálculos e segue para revisão. O alerta por valor não comprova fraude.
- Se o CSV estiver ausente, o notebook informa o problema. Se houver cabeçalho e nenhum registro válido, o JSON terá resumo vazio, lista de alertas vazia e período nulo.
