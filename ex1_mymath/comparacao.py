# Importar as bibliotecas
import MyMath
import math


# Funcao para comparar os resultados das duas bibliotecas
def comparar(nome, resultado_mymath, resultado_math):

    print("\n", nome)

    # Apresentar os resultados obtidos
    print("MyMath:", resultado_mymath)
    print("Math:", resultado_math)

    # Calcular a diferenca absoluta
    diferenca = abs(resultado_mymath - resultado_math)
    print("Diferenca:", diferenca)

    # Comparar a precisao das casas decimais
    for casas in [3, 6, 10, 15]:

        if round(resultado_mymath, casas) == round(resultado_math, casas):
            print(casas, "casas decimais: iguais")
        else:
            print(casas, "casas decimais: diferentes")

    # Comentar os resultados obtidos
    if diferenca == 0:
        print("Os resultados sao iguais.")
    elif round(resultado_mymath, 15) == round(resultado_math, 15):
        print("Diferenca so depois da 15.a casa decimal (arredondamento dos numeros reais).")
    else:
        print("Existe uma diferenca entre os resultados.")


# Comparar as funcoes matematicas
comparar("Raiz quadrada", MyMath.raiz_quadrada(25), math.sqrt(25))

comparar("Fatorial", MyMath.fatorial(5), math.factorial(5))

comparar("Seno", MyMath.seno(1, 10), math.sin(1))

comparar("Cosseno", MyMath.cosseno(1, 10), math.cos(1))

comparar("Tangente", MyMath.tangente(1, 10), math.tan(1))

comparar("Cotangente", MyMath.cotangente(1, 10), 1 / math.tan(1))

comparar("Exponencial", MyMath.exponencial(1, 10), math.exp(1))
