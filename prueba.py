palabra = input("Ingrese una palabra ")


print(palabra.upper())
print(palabra.lower())
print(palabra.title())

frase = input("Ingrese una frase ")

print(frase.count("a"))
print(frase[:3])
print(frase[-3:])

caracteres = len(frase)

cantVoc = 0
for i in range(caracteres):

    if frase[i] == "a" or frase[i] == "e" or frase[i] == "i" or frase[i] == "o" or frase[i] == "u":
        cantVoc += 1
print(cantVoc)

palabras = []

for i in range(4):
    palabra = input("Ingrese una palabra ")
    palabras.append(palabra)

for i in range(4):
    if palabras[i].__contains__("r"):
        print(palabras[i])



palabra = input("Ingrese una palabra ")

def es_palindromo(palabra: str) -> bool:
    palabra = palabra.replace(" ", "").lower()
    return palabra == palabra[::-1]


print(es_palindromo("radar"))
print(es_palindromo("neuquen"))
print(es_palindromo("Python"))
print(es_palindromo("Anita lava la tina"))


