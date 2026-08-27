numero = int(input("Ingrese el número de que quiere calcular el factorial: "));

def factorial_lineal(numero):
    resultado = 1
    for i in range(2, numero + 1):
        resultado *= i
    return resultado

print("El factorial es: ", factorial_lineal(numero));