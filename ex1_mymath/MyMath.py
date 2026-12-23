# Calculo da raiz quadrada pelo algoritmo de Heron

def raiz_quadrada(a):

    # Nao existe raiz quadrada real de um numero negativo
    if a < 0:
        raise ValueError("Nao existe raiz quadrada real de um numero negativo.")

    # A raiz de 0 e 0 (evita a divisao por zero)
    if a == 0:
        return 0.0

    # Definir a aproximacao inicial
    x = a

    # Aplicar a formula de Heron ate o valor deixar de mudar (no maximo 2000 vezes)
    for i in range(2000):
        novo = (x + a/x) / 2
        if novo == x:
            break
        x = novo

    # Devolver o resultado obtido
    return x



# Calculo do fatorial de um numero

def fatorial(n):

    # Inicializar o resultado
    resultado = 1

    # Multiplicar os numeros de 1 ate n
    for i in range(1, n + 1):
        resultado = resultado * i

    # Devolver o fatorial
    return resultado




# Calculo do seno atraves da serie de Taylor

def seno(x, N):

    # Inicializar a soma dos termos
    soma = 0

    # Percorrer os N termos da serie
    for i in range(N):

        # Calcular cada termo da serie
        termo = (-1)**i * x**(2*i+1) / fatorial(2*i+1)

        # Adicionar o termo ao resultado anterior
        soma = soma + termo

    # Devolver o valor aproximado do seno
    return soma




# Calculo do cosseno atraves da serie de Taylor

def cosseno(x, N):

    # Inicializar a soma dos termos
    soma = 0

    # Percorrer os N termos da serie
    for i in range(N):

        # Calcular cada termo da serie
        termo = (-1)**i * x**(2*i) / fatorial(2*i)

        # Adicionar o termo ao resultado anterior
        soma = soma + termo

    # Devolver o valor aproximado do seno
    return soma




# Calculo da tangente atraves do seno e do cosseno

def tangente(x, N):

    # Dividir o seno pelo cosseno
    resultado = seno(x, N) / cosseno(x, N)

    # Devolver o resultado obtido
    return resultado




# Calculo da cotangente atraves do cosseno e do seno

def cotangente(x, N):

    # Dividir o cosseno pelo seno
    resultado = cosseno(x, N) / seno(x, N)

    # Devolver o resultado obtido
    return resultado




# Calculo da exponencial atraves da serie de Taylor

def exponencial(x, N):

    # Inicializar a soma
    soma = 0

    # Repetir o calculo N vezes
    for i in range(N):

        # Calcular a potencia
        potencia = x**i

        # Calcular o fatorial
        denominador = fatorial(i)

        # Calcular o termo da serie
        termo = potencia / denominador

        # Acumular os termos
        soma = soma + termo

    # Devolver o resultado final
    return soma


