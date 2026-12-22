# Executar este ficheiro para iniciar o programa.
import cinema

# Cada linha contém o número de filas, as cadeiras por fila e o preço em euros.
# Para configurar as salas, alterar estes valores antes de executar o programa.
configuracao = [
    (15, 10, 5),  # Sala 1
    (10, 8, 6),   # Sala 2
    (12, 10, 7),  # Sala 3
    (8, 6, 8),    # Sala 4
    (10, 10, 9)   # Sala 5
]

horarios = ["15h00", "18h00", "21h00"]


# Criar uma lista de salas. Cada sala guarda três mapas independentes.
def criar_centro():
    centro = []
    for filas, colunas, preco in configuracao:
        sessoes = []
        for hora in horarios:
            sessoes.append(cinema.criar_sala(filas, colunas))
        centro.append(sessoes)
    return centro

# Escolher uma sala e uma sessão e converter as escolhas em índices.
def escolher_sessao():
    for i in range(len(configuracao)):
        filas, colunas, preco = configuracao[i]
        print(f"Sala {i + 1} - {filas * colunas} lugares - {preco:.2f} €")
    numero = cinema.ler_inteiro("Escolhe a sala: ", 1, len(configuracao)) - 1

    for i in range(len(horarios)):
        print(i + 1, "-", horarios[i])
    sessao = cinema.ler_inteiro("Escolhe a sessão (1 a 3): ", 1, len(horarios)) - 1
    return numero, sessao


# Recolher os dados da reserva e apresentar o valor a pagar.
def pedir_reserva(sala, preco):
    filas = len(sala)
    colunas = len(sala[0])
    # Usar apenas as letras que existem nesta sala.
    cadeiras = cinema.CADEIRAS[:colunas]

    quantidade = cinema.ler_inteiro("Quantos lugares queres reservar? ", 1, colunas)
    fila = cinema.ler_inteiro(f"Escolhe a fila (1 a {filas}): ", 1, filas) - 1

    letra = input(f"Primeira cadeira (A a {cadeiras[-1]}): ").strip().upper()
    while len(letra) != 1 or letra not in cadeiras:
        letra = input("Cadeira inválida. Escolhe outra letra: ").strip().upper()

    # A primeira cadeira tem índice 0. O fim fica depois da última cadeira.
    inicio = cadeiras.index(letra)
    fim = inicio + quantidade
    if fim > colunas:
        print("A reserva ultrapassa o fim da fila.")
    elif cinema.reservar_lugares(sala, fila, inicio, quantidade):
        print(f"Reserva confirmada na fila {fila + 1}, de {letra} a {cadeiras[fim - 1]}.")
        print(f"Total a pagar: {quantidade * preco:.2f} €")
    else:
        print("Já existe um lugar ocupado nesse conjunto. Reserva recusada.")


# Somar todas as sessões de cada sala e depois os totais das cinco salas.
def mostrar_resumo(centro):
    lotacao_total = 0
    reservados_total = 0
    receita_total = 0

    for numero in range(len(centro)):
        preco = configuracao[numero][2]
        lotacao_sala = 0
        reservados_sala = 0
        receita_sala = 0
        print(f"\nSala {numero + 1}")

        for sessao in range(len(horarios)):
            sala = centro[numero][sessao]
            lotacao, reservados, receita = cinema.resultados_sessao(sala, preco)
            cinema.mostrar_resultados(horarios[sessao], lotacao, reservados, receita)
            lotacao_sala += lotacao
            reservados_sala += reservados
            receita_sala += receita

        # No total diário, cada cadeira pode ser vendida uma vez por sessão.
        cinema.mostrar_resultados("Total da sala", lotacao_sala, reservados_sala, receita_sala)
        lotacao_total += lotacao_sala
        reservados_total += reservados_sala
        receita_total += receita_sala

    print()
    cinema.mostrar_resultados("Total do centro comercial", lotacao_total,
                              reservados_total, receita_total)


# Criar o centro uma única vez para manter as reservas entre opções do menu.
def main():
    centro = criar_centro()
    opcao = 0
    while opcao != 4:
        print("\n1 - Consultar uma sessão")
        print("2 - Reservar lugares")
        print("3 - Ver ocupação e receita de todas as salas")
        print("4 - Terminar")
        opcao = cinema.ler_inteiro("Escolhe uma opção: ", 1, 4)

        # A consulta e a reserva começam pela mesma escolha de sala e hora.
        if opcao == 1 or opcao == 2:
            numero, sessao = escolher_sessao()
            sala = centro[numero][sessao]
            preco = configuracao[numero][2]
            nome = f"Sala {numero + 1} - {horarios[sessao]}"
            print(nome)
            cinema.mostrar_sala(sala)

            if opcao == 2:
                pedir_reserva(sala, preco)

            # Mostrar a ocupação e a receita atuais da sessão escolhida.
            lotacao, reservados, receita = cinema.resultados_sessao(sala, preco)
            cinema.mostrar_resultados(nome, lotacao, reservados, receita)

        elif opcao == 3:
            mostrar_resumo(centro)

    print("Fim do programa.")


# Iniciar o menu quando este ficheiro é executado diretamente.
if __name__ == "__main__":
    main()