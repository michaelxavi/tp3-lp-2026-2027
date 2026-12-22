# Funções para gerir as reservas e a ocupação das salas.

CADEIRAS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


# Repetir a pergunta até receber um número inteiro dentro dos limites.
def ler_inteiro(mensagem, minimo, maximo):
    while True:
        try:
            numero = int(input(mensagem))
            if minimo <= numero <= maximo:
                return numero
            print("Escolhe um valor entre", minimo, "e", maximo)
        except ValueError:
            print("Introduz um número inteiro.")


# Criar um mapa de lugares para uma única sessão
def criar_sala(filas, colunas):

    # Verificar se as dimensões são válidas
    if filas < 1 or not 1 <= colunas <= len(CADEIRAS):
        raise ValueError("Dimensões inválidas.")

    # Criar uma lista vazia
    sala = []

    # Criar as filas com os lugares livres
    for fila in range(filas):
        sala.append(["."] * colunas)

    # Devolver a sala criada
    return sala


# Mostrar a ocupação da sala
def mostrar_sala(sala):

    # Obter o número de colunas
    colunas = len(sala[0])

    # Mostrar as letras das cadeiras
    print("         ", end="")

    for lugar in range(colunas):
        print(CADEIRAS[lugar], end=" ")

    print()

    # Percorrer todas as filas
    for fila in range(len(sala)):

        # Mostrar o número da fila
        print(f"Fila {fila + 1:02d}:", end=" ")

        # Mostrar os lugares da fila
        for lugar in range(colunas):
            print(sala[fila][lugar], end=" ")

        print()

    # Mostrar a legenda
    print(". = livre | O = ocupado")


# Reservar lugares consecutivos na mesma fila, como no TP2.
# A fila e a primeira cadeira já chegam convertidas em índices.
def reservar_lugares(sala, fila, inicio, quantidade):
    fim = inicio + quantidade
    colunas = len(sala[0])

    # Verificar se todos os lugares existem.
    if fila < 0 or fila >= len(sala) or inicio < 0 or quantidade < 1 or fim > colunas:
        return False

    # Verificar o conjunto inteiro antes de alterar qualquer cadeira.
    for lugar in range(inicio, fim):
        if sala[fila][lugar] == "O":
            return False

    # Marcar os lugares apenas depois de confirmar que estão todos livres.
    for lugar in range(inicio, fim):
        sala[fila][lugar] = "O"
    return True


# Calcular os resultados de uma sessão a partir do mapa atualizado.
def resultados_sessao(sala, preco):
    lotacao = len(sala) * len(sala[0])
    reservados = 0
    for fila in sala:
        reservados += fila.count("O")
    receita = reservados * preco
    return lotacao, reservados, receita

# Usar a mesma apresentação para uma sessão, uma sala ou o centro.
def mostrar_resultados(nome, lotacao, reservados, receita):
    livres = lotacao - reservados
    taxa = reservados / lotacao * 100
    print(f"{nome} | {reservados}/{lotacao} ocupados | {livres} livres "
          f"| Ocupação: {taxa:.2f}% | Receita: {receita:.2f} €")
