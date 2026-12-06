
secreto = 7
intentos = 0
intento = 0
historial = []

print("Adivina el número del 1 al 10")

# Bucle while (el Loop del diagrama)
while intento != secreto:
    entrada = input("Escribe tu número: ")

    # Validación: solo números enteros
    if not entrada.isdigit():
        print("Eso no es un número válido, intenta otra vez")
        continue

    intento = int(entrada)
    intentos = intentos + 1
    historial.append(intento)

    # Condicional (el Selection del diagrama)
    if intento == secreto:
        print("CORRECTO")
    elif intento < secreto:
        print("Intenta otra vez: el número secreto es mayor")
    else:
        print("Intenta otra vez: el número secreto es menor")

print("Lo lograste en " + str(intentos) + " intentos")

# Bucle for: recorre el historial
print("Tus intentos fueron:")
for numero in historial:
    print("-", numero)
