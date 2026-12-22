# Importar a biblioteca criada e a biblioteca matematica do Python
import MyMath
import math

# Testar a funcao raiz quadrada
print("Raiz quadrada:", MyMath.raiz_quadrada(25))

# Testar a funcao fatorial
print("Fatorial:", MyMath.fatorial(5))

# Testar as funcoes trigonometricas
print("Seno:", MyMath.seno(1, 10))
print("Cosseno:", MyMath.cosseno(1, 10))
print("Tangente:", MyMath.tangente(1, 10))
print("Cotangente:", MyMath.cotangente(1, 10))

# Testar a funcao exponencial
print("Exponencial:", MyMath.exponencial(1, 10))


# Apresentar os resultados da biblioteca math
print("\nResultados da biblioteca math:")

# Calcular a raiz quadrada
print("Raiz quadrada:", math.sqrt(25))

# Calcular o fatorial
print("Fatorial:", math.factorial(5))

# Calcular as funcoes trigonometricas
print("Seno:", math.sin(1))
print("Cosseno:", math.cos(1))
print("Tangente:", math.tan(1))
print("Cotangente:", 1 / math.tan(1))

# Calcular a exponencial
print("Exponencial:", math.exp(1))