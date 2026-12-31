"""Versão independente para conferir os resultados do notebook com pandas."""

import json
import math
import re
from datetime import date
from pathlib import Path

import pandas as pd


LIMITE_SUSPEITO = 10000.00


def data_valida(texto):
    """Exige o formato AAAA-MM-DD e uma data que exista no calendário."""
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", texto):
        return False
    try:
        date.fromisoformat(texto)
    except ValueError:
        return False
    return True


def id_inteiro(texto):
    """Normaliza os zeros à esquerda e usa -1 para marcar IDs inválidos."""
    if not re.fullmatch(r"[0-9]+", texto):
        return -1
    try:
        return int(texto)
    except ValueError:
        return -1


def centavos(texto):
    """Converte os dígitos diretamente em centavos. Zero indica valor inválido."""
    if not re.fullmatch(r"\+?(?:[0-9]+(?:\.[0-9]{0,2}0*)?|\.[0-9]{1,2}0*)", texto):
        return 0
    reais, _, fracao = texto.removeprefix("+").partition(".")
    try:
        if not math.isfinite(float(texto)):
            return 0
        return int(reais or "0") * 100 + int((fracao + "00")[:2])
    except ValueError:
        return 0


def limpar(dados):
    """Descarta linhas inválidas antes de selecionar a primeira de cada ID."""
    dados = dados.apply(lambda coluna: coluna.str.strip())
    dados["id"] = dados["id"].map(id_inteiro)
    dados["centavos"] = dados["valor"].map(centavos).astype(object)
    mascara = (
        dados["id"].ge(0)
        & dados["cliente_id"].ne("")
        & dados["tipo"].isin(["credito", "debito"])
        & dados["data"].map(data_valida)
        & dados["centavos"].gt(0)
    )
    validas = dados.loc[mascara]
    return validas.drop_duplicates(subset="id", keep="first").copy()


def agrupar_por_mes(validas):
    """Agrupa em centavos e converte para reais somente na saída."""
    validas["mes"] = validas["data"].str[:7]
    for tipo in ("credito", "debito"):
        validas[tipo] = validas["centavos"].where(validas["tipo"].eq(tipo), 0)

    grupos = validas.groupby("mes", sort=True).agg(
        quantidade=("id", "size"),
        credito=("credito", "sum"),
        debito=("debito", "sum"),
        maior=("centavos", "max"),
        menor=("centavos", "min"),
    )
    resumo = {}
    for mes, n, credito, debito, maior, menor in grupos.itertuples(name=None):
        # Com valores positivos, somar metade do divisor arredonda 0,5 para cima.
        media_centavos = (credito + debito + n // 2) // n
        resumo[mes] = {
            "quantidade": n,
            "total_credito": credito / 100,
            "total_debito": debito / 100,
            "saldo": (credito - debito) / 100,
            "media": media_centavos / 100,
            "maior_valor": maior / 100,
            "menor_valor": menor / 100,
        }
    return resumo


def analisar_com_pandas(caminho="transacoes.csv", limite=LIMITE_SUSPEITO):
    """Lê o arquivo original e devolve os campos comparáveis do relatório."""
    dados = pd.read_csv(caminho, dtype=str, keep_default_na=False, encoding="utf-8-sig")
    validas = limpar(dados)
    acima = validas["centavos"] > round(limite * 100)
    alertas = validas.loc[acima, ["id", "cliente_id", "data"]].copy()
    alertas["valor"] = validas.loc[acima, "centavos"] / 100
    return {
        "total_transacoes_validas": len(validas),
        "total_transacoes_invalidas": len(dados) - len(validas),
        "resumo_mensal": agrupar_por_mes(validas),
        "transacoes_suspeitas": alertas.to_dict(orient="records"),
    }


if __name__ == "__main__":
    try:
        resultado = analisar_com_pandas()
    except FileNotFoundError:
        raise SystemExit("Coloque transacoes.csv na pasta de execução.")
    except pd.errors.EmptyDataError:
        raise SystemExit("O CSV está vazio. Inclua o cabeçalho com os nomes das colunas.")
    tabela = pd.DataFrame.from_dict(resultado["resumo_mensal"], orient="index")
    print(tabela.rename_axis("mês").to_string(float_format="{:.2f}".format))

    arquivo = Path("relatorio.json")
    if arquivo.exists():
        nativo = json.loads(arquivo.read_text(encoding="utf-8"))
        diferencas = [k for k, valor in resultado.items() if nativo.get(k) != valor]
        if diferencas:
            raise SystemExit("Campos divergentes em " + ", ".join(diferencas))
        print("Os totais, as métricas mensais e os alertas coincidem com o JSON.")
    else:
        print("Execute o notebook para criar o JSON e comparar os resultados.")
