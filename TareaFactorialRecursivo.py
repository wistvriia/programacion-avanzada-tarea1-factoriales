n = int(input("Ingrese el número de que quiere calcular el factorial: "));

def factorial(numero):
    if (numero == 0):
        return 1
    else: 
        return numero * factorial(numero - 1);

print("El factorial es: ", factorial(n));