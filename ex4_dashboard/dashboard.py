# TP3 - Exercício 4: Painel de dados económicos do Banco de Portugal
# Lê um ficheiro CSV do BPstat (bpstat.bportugal.pt), mostra estatísticas, faz gráficos (PNG),
# filtra dados (CSV), calcula o PIB: D = C + I + G + X - M
# e cria uma página HTML com os resultados (parte opcional).

import os
import pandas as pd
import matplotlib.pyplot as plt

COR = "seagreen"    # cor de todos os gráficos


# nomes das colunas dos ficheiros CSV do BPstat
COL_SERIE = "Designação da série (PT)"   # nome de cada série (indicador)
COL_DATA = "Período de referência"       # data (AAAA-MM-DD)
COL_VALOR = "Valor"                      # valor


def ler_ficheiro():
    """Lê um ficheiro CSV do BPstat e devolve uma tabela com a coluna Data
    e uma coluna por série (ou None se der erro)."""
    nome = input("Ficheiro CSV ou endereço URL (ex.: dados/bpstat_pib_despesa.csv): ")
    try:
        try:
            dados = pd.read_csv(nome, sep=";", encoding="utf-8")
        except UnicodeDecodeError:
            # os ficheiros do BPstat vêm com a codificação latin1
            dados = pd.read_csv(nome, sep=";", encoding="latin1")
        # no BPstat cada linha é (série, data, valor): passamos a uma coluna por série
        nomes = sorted(set(dados[COL_SERIE]))     # séries sem repetições
        tabela = pd.DataFrame()
        for serie in nomes:
            linhas = dados[dados[COL_SERIE] == serie].sort_values(COL_DATA)
            if len(tabela) > 0 and list(linhas[COL_DATA]) != list(tabela["Data"]):
                print("As séries do ficheiro não têm as mesmas datas.")
                return None
            tabela["Data"] = list(linhas[COL_DATA])
            tabela[serie] = list(linhas[COL_VALOR])
        print("Ficheiro lido:", len(nomes), "séries,", len(tabela), "datas, de",
              tabela["Data"].iloc[0], "a", tabela["Data"].iloc[-1])
        return tabela
    except (FileNotFoundError, OSError):
        print("Esse ficheiro (ou endereço) não existe.")
        return None
    except KeyError:
        print("O ficheiro não tem o formato dos ficheiros do BPstat.")
        return None
    except ValueError:
        # ficheiro vazio ou que não é um CSV
        print("O ficheiro está vazio ou não é um ficheiro CSV válido.")
        return None


def escolher_coluna(tabela):
    """Mostra as colunas numeradas e devolve o nome da escolhida."""
    colunas = list(tabela.columns[1:])        # todas menos a Data
    for i in range(len(colunas)):
        print(i + 1, "-", colunas[i])
    n = int(input("Número da coluna: "))
    while n < 1 or n > len(colunas):
        n = int(input("Não existe. Número da coluna: "))
    return colunas[n - 1]


def desenhar(datas, valores, titulo, tipo, ficheiro):
    """Desenha um gráfico (barras ou linhas), guarda em PNG e mostra-o."""
    plt.figure(figsize=(10, 5))
    posicoes = list(range(len(datas)))         # 0, 1, 2, ... (uma por data)
    if tipo == "linhas":
        plt.plot(posicoes, valores, marker="o", markersize=3, color=COR)
    else:
        plt.bar(posicoes, valores, color=COR, edgecolor="black", linewidth=0.3)
    passo = len(datas) // 12 + 1               # mostrar só cerca de 12 datas no eixo
    plt.xticks(posicoes[::passo], list(datas)[::passo], rotation=60)
    plt.title(titulo + " (" + datas.iloc[0] + " a " + datas.iloc[-1] + ")",
              fontweight="bold", fontsize=11)
    plt.xlabel("Período")
    plt.ylabel("Valor (M€)")
    plt.grid(axis="y", linestyle="--", alpha=0.5)   # linhas de grelha
    plt.tight_layout()               # para nada ficar cortado
    plt.savefig(ficheiro)
    plt.show()
    print("Gráfico guardado em", ficheiro)


def estatisticas(tabela):
    """Mostra o mínimo, o máximo e a média de cada coluna (menos a data)."""
    for coluna in tabela.columns[1:]:
        print(coluna)
        print("  mínimo:", round(tabela[coluna].min(), 2))
        print("  máximo:", round(tabela[coluna].max(), 2))
        print("  média: ", round(tabela[coluna].mean(), 2))


def grafico(tabela):
    """O utilizador escolhe a coluna e o tipo de gráfico."""
    coluna = escolher_coluna(tabela)
    tipo = input("Tipo de gráfico (barras/linhas): ")
    ficheiro = "resultados/" + coluna[:30] + " - " + tipo + ".png"
    desenhar(tabela["Data"], tabela[coluna], coluna, tipo, ficheiro)


def filtrar(tabela):
    """Guarda num CSV só a coluna e os anos escolhidos."""
    coluna = escolher_coluna(tabela)
    inicio = int(input("Ano inicial: "))
    fim = int(input("Ano final: "))
    anos = tabela["Data"].str[:4].astype(int)     # "2024-T1" -> 2024
    filtrada = tabela[(anos >= inicio) & (anos <= fim)]
    filtrada = filtrada[["Data", coluna]]
    ficheiro = "resultados/filtrado_" + str(inicio) + "_" + str(fim) + ".csv"
    filtrada.to_csv(ficheiro, sep=";", decimal=",", index=False)
    print(filtrada)
    print("Dados guardados em", ficheiro)


def analise_pib(tabela):
    """PIB na ótica da despesa: D = C + I + G + X - M
    O utilizador diz qual é a coluna de cada componente."""
    componentes = {}                  # dicionário: letra -> nome da coluna
    for letra in ["C", "I", "G", "X", "M"]:
        print("\nQual é a coluna de", letra, "?")
        componentes[letra] = escolher_coluna(tabela)

    C = tabela[componentes["C"]]
    I = tabela[componentes["I"]]
    G = tabela[componentes["G"]]
    X = tabela[componentes["X"]]
    M = tabela[componentes["M"]]
    tabela["PIB (D)"] = C + I + G + X - M

    print(tabela[["Data", "PIB (D)"]])
    tabela.to_csv("resultados/pib.csv", sep=";", decimal=",", index=False)
    print("Dados guardados em resultados/pib.csv")
    desenhar(tabela["Data"], tabela["PIB (D)"], "PIB: D = C + I + G + X - M",
             "barras", "resultados/pib.png")


def pagina_html(tabela):
    """Parte opcional: cria uma página HTML com as estatísticas e todos os
    gráficos PNG da pasta resultados. Abre-se no browser."""
    with open("resultados/relatorio.html", "w", encoding="utf-8") as f:
        f.write("<html><head><meta charset='utf-8'></head><body>\n")
        f.write("<h1>Painel de dados económicos - Banco de Portugal</h1>\n")
        f.write("<h2>Estatísticas</h2>\n")
        for coluna in tabela.columns[1:]:
            f.write("<p><b>" + coluna + "</b>: mínimo " + str(round(tabela[coluna].min(), 2))
                    + ", máximo " + str(round(tabela[coluna].max(), 2))
                    + ", média " + str(round(tabela[coluna].mean(), 2)) + "</p>\n")
        f.write("<h2>Gráficos</h2>\n")
        for nome in os.listdir("resultados"):          # todos os ficheiros
            if nome.endswith(".png"):
                f.write("<h3>" + nome + "</h3>\n")
                f.write("<img src='" + nome + "' width='800'>\n")
        f.write("</body></html>\n")
    print("Página criada: resultados/relatorio.html (abre no browser)")


# ---------------- programa principal ----------------
# trabalhar sempre na pasta onde está este ficheiro (para encontrar a pasta dados)
os.chdir(os.path.dirname(os.path.abspath(__file__)))
os.makedirs("resultados", exist_ok=True)   # cria a pasta, se não existir
tabela = None
while True:
    print("\n--- MENU ---")
    print("1 - Ler ficheiro")
    print("2 - Estatísticas")
    print("3 - Gráfico")
    print("4 - Filtrar e guardar CSV")
    print("5 - Análise do PIB")
    print("6 - Criar página HTML")
    print("0 - Sair")
    opcao = input("Opção: ")

    if opcao == "0":
        break
    elif opcao == "1":
        tabela = ler_ficheiro()
    elif tabela is None:
        print("Primeiro lê um ficheiro (opção 1).")
    else:
        try:
            if opcao == "2":
                estatisticas(tabela)
            elif opcao == "3":
                grafico(tabela)
            elif opcao == "4":
                filtrar(tabela)
            elif opcao == "5":
                analise_pib(tabela)
            elif opcao == "6":
                pagina_html(tabela)
            else:
                print("Opção inválida.")
        except ValueError:
            # acontece se o utilizador escrever letras em vez de números
            print("Erro: era para escrever um número.")
