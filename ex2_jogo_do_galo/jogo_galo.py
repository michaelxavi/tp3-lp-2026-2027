# -*- coding: utf-8 -*-
"""
Created on Sun Nov  8 09:48:59 2026

@author: micha
"""

# Verifica se o jogador ganhou
def verificar_vitoria(tabuleiro, jogador):

    # Verifica as linhas
    for i in range(3):
        if (tabuleiro[i][0] == jogador and
            tabuleiro[i][1] == jogador and
            tabuleiro[i][2] == jogador):
            return True

    # Verifica as colunas
    for i in range(3):
        if (tabuleiro[0][i] == jogador and
            tabuleiro[1][i] == jogador and
            tabuleiro[2][i] == jogador):
            return True

    # Verifica as diagonais
    if (tabuleiro[0][0] == jogador and
        tabuleiro[1][1] == jogador and
        tabuleiro[2][2] == jogador):
        return True

    if (tabuleiro[0][2] == jogador and
        tabuleiro[1][1] == jogador and
        tabuleiro[2][0] == jogador):
        return True

    # Se não encontrou três símbolos iguais, ninguém ganhou
    return False


# Pedir uma linha ou coluna ao humano (repete se não for um número)
def ler_posicao(mensagem):
    while True:
        try:
            return int(input(mensagem)) - 1
        except ValueError:
            print("Tens de escrever um número entre 1 e 3.")


# Avaliar o resultado das possíveis jogadas do computador
def minimax(tabuleiro, jogador, jogadas):

    # Verificar se o jogador X ganhou
    if verificar_vitoria(tabuleiro, "X"):
        return 10 - jogadas

    # Verificar se o jogador O ganhou
    if verificar_vitoria(tabuleiro, "O"):
        return jogadas - 10

    # Verificar se ocorreu um empate
    if jogadas == 9:
        return 0

     # NOVO - Inicializar a melhor pontuação
    if jogador == "X":
        melhor = -11
    else:
        melhor = 11

            # Percorrer todas as linhas do tabuleiro
    for linha in range(3):

        # Percorrer todas as colunas do tabuleiro
        for coluna in range(3):

            # Verificar se a posição está vazia
            if tabuleiro[linha][coluna] == " ":

                # Simular a jogada do jogador atual
                tabuleiro[linha][coluna] = jogador

                # NOVO - Simular a resposta do adversário
                if jogador == "X":
                    valor = minimax(tabuleiro, "O", jogadas + 1)
                    melhor = max(melhor, valor)

                else:
                    valor = minimax(tabuleiro, "X", jogadas + 1)
                    melhor = min(melhor, valor)

                # Desfazer a jogada simulada
                tabuleiro[linha][coluna] = " "

    # Devolver a melhor pontuação encontrada
    return melhor


# Determinar a melhor jogada para o computador

def melhor_jogada(tabuleiro, jogador, jogadas):

    # Definir a pontuação inicial e o adversário
    if jogador == "X":
        melhor = -11
        adversario = "O"
    else:
        melhor = 11
        adversario = "X"

    # Percorrer todas as linhas do tabuleiro
    for linha in range(3):

        # Percorrer todas as colunas do tabuleiro
        for coluna in range(3):

            # Verificar se a posição está vazia
            if tabuleiro[linha][coluna] == " ":

                # Simular a jogada do computador
                tabuleiro[linha][coluna] = jogador

                # Avaliar a jogada através do Minimax
                valor = minimax(tabuleiro, adversario, jogadas + 1)

                # Desfazer a jogada simulada
                tabuleiro[linha][coluna] = " "

                # Verificar se a jogada é melhor que a anterior
                if ((jogador == "X" and valor > melhor) or
                    (jogador == "O" and valor < melhor)):

                    # Guardar a pontuação e a posição da melhor jogada
                    melhor = valor
                    melhor_linha = linha
                    melhor_coluna = coluna

    # Devolver a posição da melhor jogada
    return melhor_linha, melhor_coluna


# Inicializa os resultados dos dois jogadores
vitorias_x = 0
derrotas_x = 0
empates_x = 0

vitorias_o = 0
derrotas_o = 0
empates_o = 0

# Permite jogar várias partidas
continuar = "s"

while continuar == "s":

    # Apresentar os modos de jogo disponiveis
    print("1 - Humano contra Humano")
    print("2 - Humano contra Computador")
    print("3 - Computador contra Computador")

    # Pedir ao utilizador o modo de jogo
    modo = input("Escolhe o modo de jogo: ")

    # Verificar se a opcao escolhida e valida
    while modo not in ("1", "2", "3"):
        modo = input("Opcao invalida. Escolhe 1, 2 ou 3: ")


    # Cria um tabuleiro vazio para a nova partida
    tabuleiro = [
        [" ", " ", " "],
        [" ", " ", " "],
        [" ", " ", " "]
    ]

    jogador = "X"
    jogadas = 0
    fim_do_jogo = False

    # Continua até haver uma vitória ou um empate
    while not fim_do_jogo:

        # Mostra o tabuleiro
        print()
        print(tabuleiro[0][0], "|", tabuleiro[0][1], "|", tabuleiro[0][2])
        print("--+---+--")
        print(tabuleiro[1][0], "|", tabuleiro[1][1], "|", tabuleiro[1][2])
        print("--+---+--")
        print(tabuleiro[2][0], "|", tabuleiro[2][1], "|", tabuleiro[2][2])

        print("É a vez do jogador", jogador)


        # Verificar se é a vez do computador
        if modo == "3" or (modo == "2" and jogador == "X"):

            # Escolher a melhor jogada possível
            linha, coluna = melhor_jogada(tabuleiro, jogador, jogadas)

        else:
            # Pedir ao humano a linha e a coluna da jogada
            linha = ler_posicao("Escolhe uma linha entre 1 e 3: ")
            coluna = ler_posicao("Escolhe uma coluna entre 1 e 3: ")

            # Verificar se a posição é válida e está livre
            while (linha < 0 or linha > 2 or
                   coluna < 0 or coluna > 2 or
                   tabuleiro[linha][coluna] != " "):

                print("Posição inválida ou já ocupada. Tenta novamente.")
                linha = ler_posicao("Escolhe uma linha entre 1 e 3: ")
                coluna = ler_posicao("Escolhe uma coluna entre 1 e 3: ")

        # Coloca o símbolo do jogador na posição escolhida
        tabuleiro[linha][coluna] = jogador
        jogadas += 1

        

        # Verifica se o jogador ganhou
        if verificar_vitoria(tabuleiro, jogador):
            print("O jogador", jogador, "venceu!")

            if jogador == "X":
                vitorias_x += 1
                derrotas_o += 1
            else:
                vitorias_o += 1
                derrotas_x += 1

            fim_do_jogo = True

        # Se foram feitas 9 jogadas sem vitória, houve empate
        elif jogadas == 9:
            print("O jogo terminou empatado.")
            empates_x += 1
            empates_o += 1
            fim_do_jogo = True

        # Troca o jogador
        elif jogador == "X":
            jogador = "O"
        else:
            jogador = "X"

    # Mostra o tabuleiro final
    print()
    print(tabuleiro[0][0], "|", tabuleiro[0][1], "|", tabuleiro[0][2])
    print("--+---+--")
    print(tabuleiro[1][0], "|", tabuleiro[1][1], "|", tabuleiro[1][2])
    print("--+---+--")
    print(tabuleiro[2][0], "|", tabuleiro[2][1], "|", tabuleiro[2][2])

    # Apresenta o resultado acumulado
    print()
    print("Jogador X — vitórias:", vitorias_x,
          "derrotas:", derrotas_x, "empates:", empates_x)
    print("Jogador O — vitórias:", vitorias_o,
          "derrotas:", derrotas_o, "empates:", empates_o)

    # Pergunta se os jogadores querem outra partida
    continuar = input("Querem jogar outra partida? (s/n): ").lower()

print("Fim do jogo.")
