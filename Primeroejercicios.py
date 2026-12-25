# ADIVINA EL NUMERO
secreto = 42
numero = 0

while numero != secreto:
    numero = int(input("Adivina el número: "))
    if numero < secreto:
        print("Más alto")
    elif numero > secreto:
        print("Más bajo")

print("Adivinaste")

# PIEDRA, PAPEL O TIJERAS

jugador = input("Elige piedra, papel o tijera: ")
pc = "piedra"

if jugador == pc:
    print("Empate")
elif jugador == "papel":
    print("Ganaste")
else:
    print("Perdiste")

# CALCULADORA

n = int(input("Escribe un número: "))
resultado = 1

for i in range(1, n + 1):
    resultado = resultado * i

print(resultado)

# TRIANGULO DE NUMEROS 

filas = int(input("¿Cuántas filas? "))

for i in range(1, filas + 1):
    texto = ""
    for j in range(1, i + 1):
        texto = texto + str(j) + " "
    print(texto)

# VALIDACION DE CONTRASEÑA 

clave = input("Escribe una contraseña: ")

largo = len(clave) >= 8
mayus = False
minus = False
num = False
esp = False

for c in clave:
    if c.isupper():
        mayus = True
    if c.islower():
        minus = True
    if c.isdigit():
        num = True
    if not c.isalnum():
        esp = True

if largo and mayus and minus and num and esp:
    print("Contraseña válida")
else:
    print("Contraseña inválida")

# CONTADOR DE VOCALES

frase = input("Escribe una frase: ")
contador = 0

for letra in frase:
    if letra in "aeiouAEIOU":
        contador = contador + 1

print(contador)